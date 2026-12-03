"""Isolated reusable worker processes with per-worker pipes and failure detection."""

from multiprocessing.connection import wait
import multiprocessing as mp
import signal
import sys
from time import monotonic


class WorkerLost(RuntimeError):
    """A worker exited or its current batch missed the deadline."""


def serve(connection, domain, source, visits, max_bytes):
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    sys.set_int_max_str_digits(0)
    with connection:
        while True:
            try:
                index = connection.recv()
            except EOFError:
                return
            try:
                result = domain.evaluate(index, source, visits, max_bytes)
            except Exception as error:
                connection.send((False, error))
            else:
                connection.send((True, result))


class Workers:
    def __init__(self, count, domain, source, visits, max_bytes):
        self.processes = {}
        context = mp.get_context("spawn")
        try:
            for _ in range(count):
                parent, child = context.Pipe()
                process = context.Process(target=serve, args=(child, domain, source, visits, max_bytes))
                try:
                    process.start()
                except BaseException:
                    parent.close()
                    raise
                finally:
                    child.close()
                self.processes[parent] = process
        except BaseException:
            self.close()
            raise

    def close(self):
        for connection, process in self.processes.items():
            connection.close()
            if process.is_alive():
                process.terminate()
        for process in self.processes.values():
            process.join()
            process.close()
        self.processes.clear()

    def batch(self, start, stop, seconds):
        deadline = monotonic() + seconds
        results = [None] * (stop - start)
        assignments = iter(range(start, stop))
        active = {}

        def assign(connection):
            index = next(assignments, None)
            if index is not None:
                try:
                    connection.send(index)
                except OSError as error:
                    raise WorkerLost("worker connection closed") from error
                active[connection] = index

        sentinels = [process.sentinel for process in self.processes.values()]
        for connection in self.processes:
            assign(connection)
        while active:
            remaining = deadline - monotonic()
            if remaining <= 0:
                raise WorkerLost('worker batch timed out')
            ready = wait([*active, *sentinels], timeout=remaining)
            if not ready:
                raise WorkerLost("worker batch timed out")
            for connection in ready:
                if connection not in active:
                    raise WorkerLost("worker exited before the batch completed")
                index = active.pop(connection)
                try:
                    success, payload = connection.recv()
                except (EOFError, OSError) as error:
                    raise WorkerLost("worker connection closed before delivering its result") from error
                if not success:
                    raise payload
                results[index-start] = payload
                assign(connection)
        return results

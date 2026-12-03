"""Isolated reusable worker processes with per-worker pipes and failure detection."""

from multiprocessing.connection import wait
import multiprocessing as mp
import signal
import sys
from time import monotonic

from .search import retry_candidate


class WorkerLost(RuntimeError):
    """A worker exited before delivering its result."""


class WorkerTimeout(WorkerLost):
    """A worker batch exceeded its deadline."""


def serve(connection, domain, source, visits):
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    sys.set_int_max_str_digits(0)
    with connection:
        while True:
            try:
                assignment = connection.recv()
            except EOFError:
                return
            try:
                if assignment[0] == "retry":
                    result = retry_candidate(assignment[1], source, *assignment[2:])
                else:
                    index, byte_limit, offset, visited, subdivide, only_rank, max_half_period = assignment
                    result = domain.evaluate_chunk(index, source, visits, byte_limit, offset, visited, subdivide,
                                                   only_rank, record_deferred=True, max_half_period=max_half_period)
            except Exception as error:
                connection.send((False, error))
            else:
                connection.send((True, result))


class Workers:
    def __init__(self, count, domain, source, visits):
        self.processes = {}
        context = mp.get_context("spawn")
        try:
            for _ in range(count):
                parent, child = context.Pipe()
                process = context.Process(target=serve, args=(child, domain, source, visits))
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

    def retry(self, record, seconds, byte_limit, max_half_period, pulse):
        return self.collect(iter([("retry", record, byte_limit, max_half_period)]), 1, seconds, pulse)[0]

    def batch(self, start, stop, seconds, byte_limit, checkpoint, subdivide, pulse, only_rank=None,
              max_half_period=None):
        assignments = ((index, byte_limit, *(checkpoint if index == start else (0, 0)), subdivide,
                        only_rank, max_half_period) for index in range(start, stop))
        return self.collect(assignments, stop - start, seconds, pulse)

    def collect(self, assignments, count, seconds, pulse):
        deadline = monotonic() + seconds
        results = [None] * count
        indexed = enumerate(assignments)
        active = {}

        def assign(connection):
            assignment = next(indexed, None)
            if assignment is not None:
                index, payload = assignment
                try:
                    connection.send(payload)
                except OSError as error:
                    raise WorkerLost("worker connection closed") from error
                active[connection] = index

        sentinels = [process.sentinel for process in self.processes.values()]
        for connection in self.processes:
            assign(connection)
        while active:
            pulse()
            remaining = deadline - monotonic()
            if remaining <= 0:
                raise WorkerTimeout("worker batch timed out")
            ready = wait([*active, *sentinels], timeout=min(remaining, 1))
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
                results[index] = payload
                assign(connection)
        return results

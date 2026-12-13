'use strict';
if (navigator.clipboard) {
  document.querySelectorAll('pre > code').forEach(code=>{
    const button=document.createElement('button');
    button.type='button';
    button.textContent='Copy';
    button.setAttribute('aria-live','polite');
    button.addEventListener('click',async()=>{
      try {
        await navigator.clipboard.writeText(code.textContent);
        button.textContent='Copied';
      } catch {
        button.textContent='Select the text to copy manually';
      }
    });
    code.parentNode.after(button);
  });
}

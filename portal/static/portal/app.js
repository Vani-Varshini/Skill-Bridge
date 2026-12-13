document.querySelectorAll('textarea').forEach(field=>{const count=document.createElement('small');count.className='text-secondary';field.after(count);const update=()=>count.textContent=`${field.value.length} characters`;field.addEventListener('input',update);update();});

const themeButton=document.getElementById('theme-toggle');
const root=document.documentElement;
function syncTheme(){const dark=root.dataset.bsTheme==='dark';themeButton.textContent=dark?'☀ Light mode':'☾ Dark mode';themeButton.setAttribute('aria-pressed',String(dark));}
if(themeButton){syncTheme();themeButton.addEventListener('click',()=>{root.dataset.bsTheme=root.dataset.bsTheme==='dark'?'light':'dark';try{localStorage.setItem('skillbridge-theme',root.dataset.bsTheme)}catch(e){}syncTheme();});}

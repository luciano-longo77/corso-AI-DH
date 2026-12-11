function norm(t){t=t.normalize("NFC");if($("obar").checked){t=t.replace(/\s*\/\/\s*\(c\.[^)]*\)\s*/g," ").replace(/\s+\/\s+/g," ").replace(/\//g,"")}if($("omin").checked)t=t.toLowerCase();return t.replace(/\s+/g," ").trim()}
function align(a,b){const n=a.length,m=b.length,d=Array.from({length:n+1},(_,i)=>{const r=new Uint32Array(m+1);r[0]=i;return r});for(let j=0;j<=m;j++)d[0][j]=j;for(let i=1;i<=n;i++)for(let j=1;j<=m;j++)d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));const ops=[];let i=n,j=m,S=0,De=0,I=0;while(i>0||j>0){if(i>0&&j>0&&d[i][j]===d[i-1][j-1]+(a[i-1]===b[j-1]?0:1)){if(a[i-1]===b[j-1])ops.push(["=",a[i-1]]);else{ops.push(["s",a[i-1],b[j-1]]);S++}i--;j--}else if(i>0&&d[i][j]===d[i-1][j]+1){ops.push(["d",a[i-1]]);De++;i--}else{ops.push(["i",b[j-1]]);I++;j--}}return{ops:ops.reverse(),S,D:De,I,dist:d[n][m]}}
function cer(){
  const a=norm($("rif").value),b=norm($("pas").value);
  if(!a){$("res").innerHTML="";$("diff").textContent="Incolla un testo di riferimento.";return}
  if(a.length*b.length>4e6){$("res").innerHTML="";$("diff").textContent="Testi troppo lunghi per il calcolo nel browser: usa cer.py.";return}
  const c=align([...a],[...b]),w=align(a.split(" "),b.split(" "));
  const pc=v=>(v*100).toLocaleString("it-IT",{maximumFractionDigits:1})+"%";
  $("res").innerHTML=`<div><span class="small">CER</span><b>${pc(c.dist/[...a].length)}</b></div><div><span class="small">WER</span><b>${pc(w.dist/a.split(" ").length)}</b></div><div><span class="small">Sostituzioni</span><b>${c.S}</b></div><div><span class="small">Cancellazioni</span><b>${c.D}</b></div><div><span class="small">Inserzioni</span><b>${c.I}</b></div><div><span class="small">Caratteri del riferimento</span><b>${[...a].length}</b></div>`;
  $("diff").innerHTML=c.ops.map(o=>o[0]=="="?esc(o[1]):o[0]=="s"?`<del>${esc(o[1])}</del><ins>${esc(o[2])}</ins>`:o[0]=="d"?`<del>${esc(o[1])}</del>`:`<ins>${esc(o[1])}</ins>`).join("");
}

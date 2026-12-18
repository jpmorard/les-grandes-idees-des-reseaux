"use strict";
const $=id=>document.getElementById(id);
function element(tag,texte,classe){
 const e=document.createElement(tag);
 if(texte!==undefined)e.textContent=typeof texte==="string"?texte.replace(/ (?=[?!:;%»])/g,"\u00a0"):texte;
 if(classe)e.className=classe;
 return e
}
function lien(url,libelle,classe){const a=element("a",libelle,classe);a.href=url;return a}
const normalise=s=>s.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase().replace(/œ/g,"oe").replace(/[^a-z0-9α-ω]+/g," ").trim();
const catalogue=JSON.parse($("donnees").textContent);
const livres=Object.values(catalogue);
const collection="Les Grandes Idées des Réseaux";
const libelles={
 parcours:["Parcours d’ingénieur","Récit",["La passion","avant la carrière"],"Parcours d’un ingénieur","#173651","#79dbd0"],
 idees:["Treize idées","Initiation",["Treize idées","pour comprendre","les réseaux"],"","#006b65","#97eee0"],
 reseaux:["Ingénierie des réseaux","Ingénierie",["Réseaux"],"Concevoir, expérimenter|et vérifier","#204b92","#9fd7ff"],
 ia:["IA pour les réseaux","Intelligence artificielle",["IA pour","les réseaux"],"De la question à la solution","#8f3d28","#ffd5a0"],
 ensi:["Mathématiques ENSI","Sujets et corrigés",["Mathématiques","ENSI 1986"],"Option TA","#514579","#e1ccff"],
 maths:["Mathématiques de l’IA","Guide mathématique",["Lire les","mathématiques","de l’IA"],"","#185455","#d2e89c"]
};
const pad=n=>String(n).padStart(2,"0");
const adresse=(v,n)=>"#v="+v+"&p="+n;
function interne(url,id){
 if(url.startsWith("#p="))return "#v="+id+"&"+url.slice(1);
 const [fichier,numero]=url.split("#page=");
 const livre=livres.find(v=>v.pdf===fichier);
 if(livre&&Number.isInteger(Number(numero))&&livre.pages[Number(numero)-1])return adresse(livre.id,Number(numero));
 return url
}
const fr=x=>Number(x.toFixed(2)).toLocaleString("fr-FR");
let volume="",page=0,pages=[],parties={},figures={},filtre=false,stockage=true;
const valide=n=>Number.isInteger(n)&&n>=1&&n<=pages.length;
function lireMemoire(nom,defaut){
 try{return JSON.parse(localStorage.getItem(nom))??defaut}catch{return defaut}
}
function memoriser(nom,valeur){
 try{localStorage.setItem(nom,JSON.stringify(valeur))}
 catch{stockage=false;$("alerte").textContent="La sauvegarde locale est indisponible. Les signets restent actifs pendant cette lecture."}
}
const cle=id=>id==="maths"?"maths-ia-"+catalogue.maths.edition:"lgir-"+id;
const favoris={};
for(const livre of livres){
 const id=livre.id,nom=libelles[id][0];
 $("volume").add(new Option(nom,id));$("limite").add(new Option(nom,id));
 const sauve=lireMemoire(cle(id)+"-signets",[]);
 favoris[id]=new Set(Array.isArray(sauve)?sauve.filter(n=>Number.isInteger(n)&&livre.pages[n-1]):[])
}
function theme(sombre){
 document.documentElement.classList.toggle("sombre",sombre);
 $("theme").title=sombre?"Thème clair":"Thème sombre";
 $("theme").setAttribute("aria-label",$("theme").title);
 $("theme").querySelector("use").setAttribute("href",sombre?"#soleil":"#lune")
}
theme(lireMemoire("lgir-sombre",false));
$("theme").onclick=()=>{const v=!document.documentElement.classList.contains("sombre");theme(v);memoriser("lgir-sombre",v)};

/* Dessins originaux en projection orthographique. Aucun appel réseau. */
const tau=2*Math.PI;
const suite=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join("");
const point=(x,y,r,c)=>'<circle cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+r+'" fill="'+c+'"/>';
const chemin=(n,f,c,w=1,o=1,plus="")=>'<path d="'+suite(n+1,i=>{const [x,y]=f(i/n);return (i?"L":"M")+x.toFixed(1)+" "+y.toFixed(1)})+'" stroke="'+c+'" stroke-width="'+w+'" opacity="'+o+'" fill="none" '+plus+'/>';
function globe(){
 const mer="currentColor",orange="#e57b39",encre="var(--bleu)";
 const angle=-.31,cos=Math.cos(angle),sin=Math.sin(angle);
 const xy=(x,y)=>[320+x*cos-y*sin,214+y*cos+x*sin];
 const sph=(a,b)=>xy(169*Math.cos(b)*Math.sin(a),169*(Math.sin(b)*.92+.392*Math.cos(b)*Math.cos(a)));
 const repere=(x,y,r,c)=>point(x,y,r+3,"var(--papier)")+point(x,y,r,c);
 let g='<defs><radialGradient id="lueur" cx=".28" cy=".35" r=".75"><stop stop-color="#6bdccc" stop-opacity=".18"/><stop offset="1" stop-color="#00756c" stop-opacity=".01"/></radialGradient></defs>';
 g+=suite(18,i=>chemin(1,t=>[50+i*30,36+t*354],mer,.65,.085));
 g+=suite(12,i=>chemin(1,t=>[40+t*550,50+i*30],mer,.65,.085));
 g+=point(320,214,169,"url(#lueur)");
 g+=chemin(140,t=>xy(169*Math.cos(t*tau),169*Math.sin(t*tau)),mer,1.3,.75);
 g+=chemin(150,t=>xy(192*Math.cos(t*tau),192*Math.sin(t*tau)),mer,.8,.42,'stroke-dasharray="3 6"');
 for(let i=0;i<32;i++){
  const a=i/32*tau;
  g+=chemin(62,t=>sph(a,(t-.5)*Math.PI),mer,i%4?.68:1.04,Math.cos(a)>0?.58:.19)
 }
 for(let i=1;i<25;i++){
  const b=(i/24-.5)*Math.PI;
  g+=chemin(65,t=>sph((t-.5)*Math.PI,b),mer,.88,.53);
  g+=chemin(65,t=>sph((t+.5)*Math.PI,b),mer,.75,.19)
 }
 for(const [a,b,r,s,w,c,shift] of [[0,0,293,76,-.38,mer,0],[0,0,254,109,.42,encre,.4],[0,0,220,82,-1.02,orange,1.1]]){
  const orbit=t=>{
   const u=r*Math.cos(t),v=s*Math.sin(t);
   return[320+a+u*Math.cos(w)-v*Math.sin(w),214+b+u*Math.sin(w)+v*Math.cos(w)]
  };
  g+=chemin(94,t=>orbit(t*Math.PI),c,1.7,.88);
  g+=chemin(94,t=>orbit((1+t)*Math.PI),c,1.1,.55,'stroke-dasharray="5 5"');
  for(const t of [.18+shift,2.52+shift,3.8+shift,5.95+shift])g+=repere(...orbit(t),t>3?3.5:5,c)
 }
 const pts=[[-1.16,-.48],[-.54,-.74],[.24,-.47],[.96,-.74],[1.24,.15],[.36,.28],[-.57,.05],[-1.1,.44],[.02,.74],[.76,.58]].map(v=>sph(...v));
 for(const [i,j] of [[0,1],[0,6],[1,2],[1,6],[2,5],[2,3],[2,6],[2,4],[3,4],[4,5],[4,9],[5,6],[5,8],[5,9],[6,7],[6,8],[7,8],[8,9]]){
  g+=chemin(1,t=>pts[i].map((x,k)=>x+(pts[j][k]-x)*t),encre,1,.48)
 }
 // Un trajet d’ouest en est parmi les liaisons possibles.
 const trajet=[0,6,5,4];
 const relais=trajet.map(i=>pts[i]);
 for(const [couleur,epaisseur] of [["var(--papier)",5],[mer,2.7]]){
  g+=chemin(relais.length-1,t=>relais[Math.round(t*(relais.length-1))],couleur,epaisseur,1,'stroke-linejoin="round"')
 }
 pts.forEach(([x,y],i)=>{g+=repere(x,y,[2,6,9].includes(i)?6.2:4.7,trajet.includes(i)?mer:i%3?encre:orange)});
 $("monde").innerHTML=g
}
function jaquette(id,i){
 const [,genre,titre,sub,c,accent]=libelles[id];
 const texte=(y,taille,t,police="Georgia,serif",couleur="white")=>'<text x="19" y="'+y+'" font-size="'+taille+'" font-family="'+police+'" fill="'+couleur+'">'+t+'</text>';
 let art="";
 if(i===0)art=suite(19,k=>chemin(55,t=>[t*226-10,203+Math.sin(5.4*t+k*.076)*34+(k-9)*3],accent,1,.75));
 if(i===1)art=suite(15,k=>chemin(52,t=>[100+Math.cos(t*tau)*Math.cos(k*.205)*73-Math.sin(t*tau)*Math.sin(k*.205)*27,191+Math.sin(t*tau)*Math.cos(k*.205)*27+Math.cos(t*tau)*Math.sin(k*.205)*73],accent,.85,.85));
 if(i===2)art=suite(14,k=>chemin(2,t=>[108+(t===.5?0:t<.5?-104:104),t===.5?195-k*5:260-k*6],accent,1,.83))+suite(14,k=>chemin(2,t=>[108+(t===.5?0:t<.5?-104:104),t===.5?180+k*6:111+k*6],accent,1,.55));
 if(i===3){
  const reseau=[3,5,4,2].map((n,j)=>Array.from({length:n},(_,k)=>[20+54*j,191+28*(k-(n-1)/2)]));
  for(let j=1;j<4;j++)for(const a of reseau[j-1])for(const b of reseau[j])art+=chemin(1,t=>t?a:b,accent,.85,.65);
  for(const a of reseau.flat())art+=point(...a,4.4,accent)
 }
 if(i===4)art=suite(21,k=>chemin(80,t=>[101+81*Math.cos(t*tau),190+56*Math.sin(2*t*tau+k*.078)],accent,.9,.7));
 if(i===5)art=suite(23,k=>chemin(52,t=>[219*t-10,186+(k-11)*4.3+30*Math.cos(6*t+k*.108)],accent,.84,.83))+suite(15,k=>chemin(25,t=>[k*15.3-7,186+(t*22-11)*4.3+30*Math.cos(6*(k*15.3+3)/219+t*22*.108)],accent,.75,.6));
 // Mettre en évidence un signal ou un chemin propre à chaque discipline.
 const courbes=[
  t=>[t*226-10,203+Math.sin(5.4*t+9*.076)*34],
  t=>[100+73*Math.cos(t*tau),191+27*Math.sin(t*tau)],
  t=>[108+(t-.5)*208,160+130*Math.abs(t-.5)],
  t=>[[20,191],[74,163],[128,205],[182,177]][Math.round(t*3)],
  t=>[101+81*Math.cos(t*tau),190+56*Math.sin(2*t*tau+.78)],
  t=>[219*t-10,186+30*Math.cos(6*t+11*.108)]
 ];
 const trajet=courbes[i];
 const jalons=i===3?[0,1/3,2/3,1]:i===2?[.16,.5,.84]:[.16,.45,.72];
 art+='<g stroke-linejoin="round">'+chemin(i===3?3:80,trajet,c,3.8,.9)+chemin(i===3?3:80,trajet,"#fff",1.65)+'</g>';
 for(const t of jalons)art+=point(...trajet(t),5,c)+point(...trajet(t),3.2,"#fff");
 return '<svg viewBox="0 0 200 286" aria-hidden="true"><rect width="200" height="286" fill="'+c+'"/>'+
 texte(23,9.3,pad(i+1)+"   /   "+genre.toUpperCase(),"Arial,sans-serif",accent)+
 titre.map((t,j)=>texte(55+j*24,t.length>=15?20:22,t)).join("")+
 sub.split("|").map((t,j)=>texte(55+titre.length*24+j*14,12.4,t,"Arial,sans-serif")).join("")+'<g transform="translate(0 11) scale(1 .91)">'+art+'</g>'+
 texte(271,10,"Jean-Pierre Morard","Arial,sans-serif")+'</svg>'
}
function lienCahier(){
 return lien("raisonner_avec_les_illustrations_fr.html","Raisonner avec les illustrations · "+Object.keys(lecturesFigures).length+" questions","lienCahier")
}
function accueil(){
 if($("rayon").children.length)return;
 globe();
 $("rayon").after(lienCahier());
 $("nombre").textContent=livres.reduce((a,b)=>a+b.pages.length,0).toLocaleString("fr-FR")+" pages";
 livres.forEach((v,i)=>{
  const div=element("div",undefined,"tome"),a=lien(adresse(v.id,2),undefined,"couverture");
  a.innerHTML=jaquette(v.id,i);a.setAttribute("aria-label",v.titre+" · Ouvrir le sommaire");
  const desc=element("div",undefined,"description");desc.append(lien(a.href,v.titre),v.public);
  const ligne=element("div",undefined,"ligne"),f=lien(v.pdf,undefined,"tele");
  f.innerHTML='<svg><use href="#telecharger"/></svg>PDF';
  f.setAttribute("aria-label","Télécharger le PDF · "+v.titre);f.download="";
  ligne.append(element("span",v.pages.length+" pages"),f);
  div.append(a,desc,ligne);$("rayon").append(div)
 })
}
function liste(active){
 $("rayon").classList.toggle("liste",active);
 $("mosaique").setAttribute("aria-pressed",String(!active));
 $("table").setAttribute("aria-pressed",String(active))
}
$("mosaique").onclick=()=>liste(false);$("table").onclick=()=>liste(true);

/* Même index pour les deux recherches, limité au volume si nécessaire. */
const index=new Map();
function correspondances(id,requete,seulement=false,partie=0){
 const q=normalise(requete),mots=q.split(" ").filter(Boolean);
 const numero=q.match(/^(?:p |page )?(\d+)$/);
 const defi=id==="maths"&&q.match(/^defis? ?(\d+)$/);
 const question=id==="maths"&&q.match(/^q ?(\d+)$/);
 const resultats=[];
 for(const p of catalogue[id].pages){
  if((seulement&&!favoris[id].has(p.n))||(partie&&p.part!==partie))continue;
  if(numero&&p.n!==Number(numero[1]))continue;
  if(defi){
   const code=Number(defi[1]);
   if(code<1||code>26)continue;
   const debut=code<=2?231:233+2*(code-3);
   if(p.n!==debut&&p.n!==debut+1)continue
  }
  let rang=0,extrait="";
  if(q&&!numero&&!defi){
   if(!index.has(p))index.set(p,[normalise(p.t),normalise(p.txt),normalise([...(p.carte||[]),catalogue[id].figures?.[p.n]?.titre||"",texteFigures(id,p)].join(" "))]);
   const [titre,texte,aide]=index.get(p);
   if(question?!titre.startsWith("q"+Number(question[1])+" "):mots.some(m=>!titre.includes(m)&&!texte.includes(m)&&!aide.includes(m)))continue;
   rang=question||titre.includes(q)?0:mots.every(m=>titre.includes(m))?1:texte.includes(q)?2:3;
   const debut=Math.max(0,texte.indexOf(mots[0])-34);
   extrait=(debut?"…":"")+p.txt.slice(debut,debut+128).replaceAll("\n"," ")+"…"
  }
  resultats.push({p,id,rang,extrait})
 }
 return resultats.sort((a,b)=>a.rang-b.rang||a.p.n-b.p.n)
}
function global(signets){
 const bloc=$("resultats"),id=$("limite").value,q=$("requete").value.trim();
 bloc.replaceChildren();
 if(!signets&&!q){
  $("bilan").textContent="Rechercher un mot, une expression ou un numéro de page.";
  for(const [v,n,t] of [["idees",6,"Le voyage d’une phrase"],["reseaux",6,"Supports et architectures"],["maths",171,"Régression et collecte"],["maths",175,"SVM et noyaux"],["maths",215,"Consulter le guide avec le RAG"]]){
   if(!id||v===id)bloc.append(lien(adresse(v,n),t))
  }
  return
 }
 const resultats=livres.filter(v=>!id||id===v.id).flatMap(v=>correspondances(v.id,q,signets)).sort((a,b)=>a.rang-b.rang);
 const nb=resultats.length;
 $("bilan").textContent=nb?nb+(signets?" signet":" résultat")+(nb>1?"s":""):
  signets?"Aucun signet. Marquez une page pour la retrouver ici.":"Aucun résultat. Essayez un autre mot ou élargissez la recherche.";
 let offset=0;
 function suiteResultats(){
  bloc.querySelector("button")?.remove();
  for(const {p,id,extrait} of resultats.slice(offset,offset+35)){
   const a=lien(adresse(id,p.n));
   a.append(element("small",libelles[id][0]+" · p. "+p.n),element("b",p.t));
   if(extrait)a.append(element("p",extrait));
   bloc.append(a)
  }
  offset+=35;
  if(nb>offset){
   const b=element("button","Afficher les résultats suivants","action");
   b.onclick=suiteResultats;bloc.append(b)
  }
 }
 suiteResultats();bloc.scrollTop=0
}
function ouvrirDialogue(signets=false){
 if($("panneau").classList.contains("ouvert"))menu(false);
 $("titreDialogue").textContent=signets?"Mes signets":"Rechercher dans les livres";
 $("requete").value="";$("limite").value="";$("filtrer").hidden=signets;
 global(signets);$("dialogue").showModal();
 if(!signets)$("requete").focus()
}
$("ouvrir").onclick=()=>ouvrirDialogue();
$("mes").onclick=()=>ouvrirDialogue(true);
$("resultats").onclick=e=>{if(e.target.closest("a"))$("dialogue").close()};
$("requete").oninput=$("limite").onchange=()=>global(false);
$("requete").onkeydown=e=>{if(e.key==="Enter")$("resultats").querySelector("a")?.click()};
for(const d of document.querySelectorAll("dialog")){
 d.querySelector("button").onclick=()=>d.close();
 d.onclick=e=>{const r=d.getBoundingClientRect();if(e.target===d&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))d.close()}
}
function selection(){
 const bloc=$("liste"),courant=bloc.querySelector("[aria-current]");
 if(courant)courant.removeAttribute("aria-current");
 const cible=bloc.querySelector('[data-page="'+page+'"]');
 if(!cible)return;
 cible.setAttribute("aria-current","page");
 const section=cible.closest("details");
 if(section)section.open=true;
 const r=cible.getBoundingClientRect(),b=bloc.getBoundingClientRect();
 if(r.top<b.top||r.bottom>b.bottom)bloc.scrollTop+=r.top-b.top-b.height/3
}
function chercher(){
 const q=$("recherche").value,part=Number($("parties").value);
 const resultats=correspondances(volume,q,filtre,part);
 const liste=$("liste");liste.replaceChildren();
 $("compte").textContent=resultats.length+(resultats.length>1?" pages":" page");
 if(!resultats.length){
  liste.append(element("p",filtre&&!favoris[volume].size?"Aucun signet dans ce livre.":"Aucun résultat. Essayez un autre mot ou sélectionnez « Tout afficher »."))
 }
 let groupe=liste;
 for(const {p,rang,extrait} of resultats){
  if(!q&&!filtre&&!part&&p.n===p.part){
   groupe=liste;
   if(pages[p.n]?.part===p.part){
    groupe=element("details");groupe.append(element("summary",parties[p.part]));liste.append(groupe)
   }
  }
  const a=lien(adresse(volume,p.n)),label=element("span",(favoris[volume].has(p.n)?"★ ":"")+p.t);
  if(rang>1)label.append(element("small",extrait));
  if(groupe===liste&&!part&&!q&&!filtre)a.className="seul";
  a.dataset.page=p.n;a.append(element("b",p.n),label);groupe.append(a)
 }
 liste.scrollTop=0;selection()
}
const mobile=matchMedia("(max-width:860px)");
function menu(ouvrir){
 const visible=ouvrir&&mobile.matches;
 $("panneau").classList.toggle("ouvert",visible);
 $("sommaireMobile").setAttribute("aria-expanded",String(visible));
 $("voile").hidden=!visible;
 $("lecture").inert=visible;document.querySelector(".entete").inert=visible;
 if(ouvrir){$("recherche").focus();selection()}
 else if(mobile.matches&&$("panneau").contains(document.activeElement))$("sommaireMobile").focus({preventScroll:true})
}
mobile.addEventListener("change",()=>menu(false));
$("sommaireMobile").onclick=()=>menu(true);
$("fermer").onclick=$("voile").onclick=()=>menu(false);
$("autre").onclick=()=>menu(true);
$("panneau").onclick=e=>{if(e.target.closest("a")&&mobile.matches)menu(false)};
$("volume").onchange=()=>{if(mobile.matches)menu(false);location.hash=adresse($("volume").value,2)};
$("recherche").oninput=$("parties").onchange=chercher;
$("recherche").onkeydown=e=>{if(e.key==="Enter")$("liste").querySelector("a")?.click()};
function signets(actif){filtre=actif;$("signets").setAttribute("aria-pressed",String(filtre));chercher()}
$("signets").onclick=()=>signets(!filtre);
$("reset").onclick=()=>{$("recherche").value="";$("parties").value="";signets(false)};
function compteur(){
 const nb=Object.values(favoris).reduce((a,s)=>a+s.size,0),b=$("mes").querySelector("b");
 b.hidden=!nb;b.textContent=String(nb)
}
function etoile(){
 const actif=favoris[volume].has(page),b=$("marquer");
 b.setAttribute("aria-pressed",String(actif));
 b.title=actif?"Retirer ce signet":"Marquer cette page";
 b.setAttribute("aria-label",b.title);compteur()
}
$("marquer").onclick=()=>{
 const f=favoris[volume];
 if(f.has(page))f.delete(page);else f.add(page);
 memoriser(cle(volume)+"-signets",[...f]);etoile();chercher()
};
function experience(source,f){
 const section=element("section");section.className="experience";section.id="essai-"+source;
 const titre=element("h2",f.titre);
 const [lib,min,max,pas,initial]=[
  ["Rang conservé",1,2,1,1],["Pas du gradient",0,1.1,.05,.75],
  ["Délai observé (ms)",5,9,.1,7],["Part des requêtes en pointe (%)",0,100,1,40]
 ][f.id];
 const curseur=element("input"),label=element("label"),sortie=element("output"),trace=element("div");
 Object.assign(curseur,{type:"range",id:"reglage-"+source,min,max,step:pas,value:initial});
 label.htmlFor=curseur.id;sortie.setAttribute("for",curseur.id);
 trace.setAttribute("aria-hidden","true");
 section.append(titre);
 if(page!==f.planche)section.append(illustration(f.chemin,f.desc,null,f.titre));
 section.append(element("p",f.note),label,curseur,trace,sortie);
 function calcul(){
  const v=Number(curseur.value);
  label.textContent=lib+" · "+fr(v);
  let dessin="",resultat="";
  const rect=(x,y,w,h,fill)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="5" fill="'+fill+'"/>';
  const mot=(x,y,t,c="#143449")=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" fill="'+c+'" font-size="16" font-weight="600">'+t+'</text>';
  const mer="#00685f",brun="#a4471e";
  if(f.id===0){
   dessin+=mot(56,44,"Rang "+v)+mot(303,44,v===1?"90 %":"100 %");
   const cases=v===1?[1.5,1.5,1.5,1.5]:[2,1,1,2];
   cases.forEach((c,i)=>{
    const x=121+(i%2)*61,y=4+Math.floor(i/2)*45;
    dessin+=rect(x,y,57,41,c===2?"#143449":c===1?"#c9e6e1":mer)+mot(x+28,y+26,fr(c),c===1?"#143449":"white")
   });
   resultat=v===1?"90 % de la somme des carrés. Les quatre pixels se confondent.":"100 % de la somme des carrés. Le contraste de la diagonale réapparaît."
  }else if(f.id===1){
   const ecarts=Array.from({length:5},(_,k)=>-20*(1-2*v)**k);
   const points=ecarts.map((d,i)=>[44+74*i,50-d*.75]);
   for(const [y,t] of [[20,"+40"],[50,"0"],[80,"−40"]]){
    dessin+='<path d="M37 '+y+'H350" stroke="'+(y===50?"#587480":"#d6e0e5")+'" />'+mot(17,y+5,t)
   }
   dessin+='<path d="M44 10V88" stroke="#799097"/><polyline fill="none" stroke="'+mer+'" stroke-width="3" points="'+points.map(x=>x.join(",")).join(" ")+'"/>';
   for(const [x,y] of points)dessin+='<circle cx="'+x+'" cy="'+y+'" r="5" stroke="white" stroke-width="1.5" fill="'+brun+'"/>';
   resultat="Écarts à 20 ms après chaque étape, en ms. "+ecarts.map(fr).join(" → ")+". Facteur multiplicatif "+fr(1-2*v)+"."
  }else{
   const a=f.id===2?1/(1+Math.exp(2*(v-7))):v/100;
   dessin+=rect(10,31,340,35,"#dbe6e8")+rect(10,31,340*a,35,f.id===2?mer:brun);
   if(f.id===2){
    dessin+=mot(180,22,"Probabilité de chaque groupe");
    dessin+=mot(64,88,"A · "+fr(100*a)+" %",mer)+mot(293,88,"B · "+fr(100*(1-a))+" %");
    dessin+='<path d="M180 28V70" stroke="#39566a" stroke-dasharray="3 3"/>';
    resultat="Groupe A · "+fr(100*a)+" %. Groupe B · "+fr(100*(1-a))+" %. Les k-moyennes choisissent "+(v<=7?"A":"B")+(v===7?" par convention.":".")
   }else{
    dessin+=mot(180,22,"Erreur absolue moyenne")+mot(29,88,"0 ms")+mot(326,88,"18 ms");
    dessin+=mot(180,88,fr(18*a)+" ms",brun);
    dessin+='<path d="M'+(10+340*a)+' 28v42" stroke="#143449" stroke-width="2"/>';
    resultat="Avec "+fr(v)+" % de requêtes en pointe, la droite de nuit donne une erreur moyenne de "+fr(18*a)+" ms."
   }
  }
  trace.innerHTML='<svg viewBox="0 0 360 96" xmlns="http://www.w3.org/2000/svg">'+dessin+'</svg>';
  sortie.textContent=resultat
 }
 curseur.oninput=calcul;calcul();
 section.append(lien(adresse("maths",source),"Leçon p. "+source)," · ",lien(f.url,"Inspiration · Dive into Deep Learning"));
 return section
}

function commande(texte,nom,action){
 const b=element("button",texte);
 b.type="button";b.title=nom;b.setAttribute("aria-label",nom);b.onclick=action;
 return b
}
function agrandir(vue,titre,description){
 const dialog=$("loupeImage"),zone=dialog.querySelector("div");
 const fermer=dialog.querySelector('button[aria-label="Fermer"]');
 const barre=element("header"),legende=element("footer"),taille=element("output");
 const niveaux=[1,1.5,2,3,4],ajuster=commande("Ajuster","Adapter au cadre",()=>changer(0));
 let index=0;
 const moins=commande("−","Réduire le dessin",()=>changer(index-1));
 const plus=commande("+","Agrandir le dessin",()=>changer(index+1));
 taille.setAttribute("aria-label","Niveau de zoom");
 function changer(n){
  const largeur=vue.offsetWidth,hauteur=vue.offsetHeight;
  const x=largeur?(zone.scrollLeft+zone.clientWidth/2-vue.offsetLeft)/largeur:.5;
  const y=hauteur?(zone.scrollTop+zone.clientHeight/2-vue.offsetTop)/hauteur:.5;
  index=Math.max(0,Math.min(n,niveaux.length-1));
  const pct=100*niveaux[index];
  vue.style.width=pct+"%";
  taille.textContent=pct+" %";
  moins.disabled=index===0;plus.disabled=index===niveaux.length-1;
  zone.scrollTo(vue.offsetLeft+vue.offsetWidth*x-zone.clientWidth/2,
                vue.offsetTop+vue.offsetHeight*y-zone.clientHeight/2)
 }
 zone.tabIndex=0;
 zone.setAttribute("aria-label","Dessin agrandi. Utilisez les flèches pour vous déplacer.");
 zone.ondblclick=()=>changer(index?0:2);
 zone.replaceChildren(vue);
 barre.append(moins,taille,plus,ajuster,fermer);
 legende.append(element("strong",titre));
 if(description&&titre!==description)legende.append(document.createTextNode(description));
 dialog.replaceChildren(barre,zone,legende);
 dialog.onkeydown=e=>{
  if(e.ctrlKey||e.altKey||e.metaKey)return;
  const n={"+":index+1,"=":index+1,"-":index-1,"0":0}[e.key];
  if(typeof n==="number"){e.preventDefault();changer(n)}
 };
 dialog.onclose=()=>{zone.replaceChildren();zone.ondblclick=null;dialog.onkeydown=null};
 dialog.showModal();
 changer(0);zone.scrollTo(0,0);
 zone.focus({preventScroll:true})
}
const lecturesFigures=catalogue.maths.lectures;
const guideImage=source=>lecturesFigures[source.split("/").pop()];
function texteFigures(id,p){
 const guides=Object.values(p.lectures||{});
 if(p.schema)guides.push(guideImage(p.schema.chemin));
 for(const [type,src] of p.flux||[])if(type==="svg")guides.push(guideImage(src));
 if(id==="maths")for(const film of catalogue.maths.animations)if(film.page===p.n)guides.push(guideImage(film.gif));
 return guides.flatMap(guide=>Object.values(guide)).join(" ")
}
function raisonnement(guide){
 const pli=element("details",undefined,"raisonnement");
 const titre=element("summary","Voir le raisonnement");
 const corps=element("div");
 corps.append(element("p",guide.raisonnement));
 if(guide.prolongement)corps.append(element("p",guide.prolongement,"prolongement"));
 pli.append(titre,corps);
 pli.ontoggle=()=>{titre.textContent=pli.open?"Masquer le raisonnement":"Voir le raisonnement"};
 return pli
}
function illustration(source,label,box,titre,guide){
 const schema=source.endsWith(".svg");
 if(schema)guide=guideImage(source);
 function image(){
  const cadre=element("span",undefined,"visuel"),img=element("img");
  img.alt=label;
  if(box){
   const [x,y,x2,y2]=box,w=x2-x,h=y2-y;
   cadre.classList.add("coupe");
   cadre.style.aspectRatio=w+"/"+h;
   cadre.style.width=(w*1.63)+"px";
   img.className="decoupe";
   Object.assign(img.style,{left:(-100*x/w)+"%",top:(-100*y/h)+"%",width:(595.3*100/w)+"%",height:(841.89*100/h)+"%"})
  }
  img.onerror=()=>{$("absent").hidden=false};
  img.src=source;cadre.append(img);return cadre
 }
 const fig=element("figure"),bouton=element("button",undefined,"ouvrirImage");
 bouton.title="Agrandir l’illustration";
 bouton.setAttribute("aria-haspopup","dialog");
 bouton.setAttribute("aria-label",bouton.title+" · "+(titre||label));
 bouton.append(image());fig.append(bouton);
 bouton.onclick=()=>agrandir(image(),titre||pages[page-1].t,box?"":label);
 if(schema){
  fig.className="planche";
  const entete=element("span",undefined,"enTeteFigure");
  const loupe=element("span","Agrandir");
  loupe.insertAdjacentHTML("afterbegin",'<svg aria-hidden="true"><use href="#loupe"/></svg>');
  entete.append(element("span","FIGURE  ·  P. "+page),loupe);
  bouton.prepend(entete);
  if(!guide)fig.append(element("figcaption",label))
 }else if(!box)fig.append(element("figcaption",label));
 if(guide){
  if(!schema)fig.classList.add("extraitGuide");
  fig.prepend(element("div",guide.question,"questionFigure"));
  const caption=element("figcaption");
  caption.append(raisonnement(guide));fig.append(caption)
 }
 return fig
}
// Les étapes sont les images exactes des GIF, avec leurs durées d’origine.
const films=[
 [176,"Séparer les anneaux","Suivez les disques et les losanges. À quelle hauteur placer le plan entre les deux groupes ?"],
 [239,"Comparer deux départs des k-moyennes","Suivez les triangles. La séparation finale des six points dépend-elle des centres de départ ?"],
 [40,"Faire tourner l’axe de projection","Repérez l’angle auquel les projections conservent le plus de variance."],
 [259,"Distinguer précision et biais","Comparez les deux nuages à la verticale de 16 ms. Lequel se rapproche de la cible ?"]
];
function repereFilm(id,k,n){
 const x=k/(n-1);
 if(id===0){
  const u=Math.min(k/(n-2),1),z=u*u*(3-2*u);
  return k===n-1?"Le plan à 5 est à égale distance de 1 et de 9.":"Hauteurs des deux anneaux · "+fr(z)+" et "+fr(9*z)
 }
 if(id===1)return k===n-1?"Les deux partages sont stables. Le second a le coût le plus faible.":k<=4?"Observez les centres de départ.":"Les centres se rapprochent des moyennes des groupes.";
 if(id===2){
  const angle=Math.round(-45+180*x);
  return "Axe à "+angle+"° · "+fr(50+40*Math.sin(2*angle*Math.PI/180))+" % de la variance conservée."
 }
 const effectif=2**(k+1);
 return effectif+" mesures par moyenne"+(k===n-1?" · La nuit seule, les moyennes se resserrent autour de 10 ms.":"")
}
function animation(id){
 const [,titre,consigne]=films[id],{images,gif}=catalogue.maths.animations[id];
 const guide=guideImage(gif);
 const bloc=element("section",undefined,"film"),photo=element("img");
 const commandes=element("div",undefined,"pupitre"),curseur=element("input"),position=element("span");
 const explication=element("p",undefined,"indice"),cadre=element("button",undefined,"arretImage");
 let etape=0,horloge=null;
 const jouer=commande("Lire","Lire l’animation",()=>horloge===null?lire():pause());
 const avant=commande("‹","Image précédente",()=>aller(etape-1));
 const apres=commande("›","Image suivante",()=>aller(etape+1));
 Object.assign(curseur,{type:"range",min:0,max:images.length-1,step:1,value:0});
 curseur.setAttribute("aria-label","Étape de l’animation");
 position.setAttribute("aria-hidden","true");
 function pause(){
  clearTimeout(horloge);horloge=null;
  jouer.textContent=etape===images.length-1?"Rejouer":"Lire";
  jouer.setAttribute("aria-label",jouer.title=jouer.textContent+" l’animation")
 }
 function montrer(k){
  etape=k;photo.src=images[k][0];curseur.value=k;
  position.textContent=(k+1)+" / "+images.length;
  avant.disabled=!k;apres.disabled=k===images.length-1;
  explication.textContent=repereFilm(id,k,images.length);
  photo.alt=titre+" · "+explication.textContent;
  curseur.setAttribute("aria-valuetext","Image "+(k+1)+" sur "+images.length+". "+explication.textContent);
  if(!apres.disabled)new Image().src=images[k+1][0]
 }
 function aller(k){montrer(k);pause()}
 function lire(){
  if(apres.disabled)montrer(0);
  jouer.textContent="Pause";jouer.setAttribute("aria-label",jouer.title="Mettre l’animation en pause");
  function suite(){
   horloge=setTimeout(()=>{
    if(!bloc.isConnected||!bloc.getClientRects().length||document.hidden){pause();return}
    if(!photo.complete){suite();return}
    montrer(etape+1);
    if(apres.disabled)pause();else suite()
   },images[etape][1])
  }
  suite()
 }
 photo.onerror=()=>{pause();$("absent").hidden=false};
 Object.assign(photo,{width:960,height:562});
 curseur.oninput=()=>aller(Number(curseur.value));
 cadre.setAttribute("aria-label","Agrandir l’image actuelle");
 cadre.append(photo);
 cadre.onclick=()=>{
  pause();
  const vue=element("span",undefined,"visuel");
  vue.append(photo.cloneNode());agrandir(vue,titre,explication.textContent)
 };
 commandes.append(jouer,avant,curseur,apres,position);
 const ouvrir=lien(gif,"Ouvrir le GIF");
 bloc.append(element("h2",titre),element("p",consigne),cadre,commandes,explication,raisonnement(guide),ouvrir);
 montrer(0);
 return bloc
}
function mathml(xml){
 const arbre=new DOMParser().parseFromString(xml,"application/xml").documentElement;
 if(arbre.localName!=="math"||arbre.namespaceURI!=="http://www.w3.org/1998/Math/MathML")throw Error("Formule invalide");
 return document.importNode(arbre,true)
}
function paragraphe(t,style){
 const el=element("p",undefined,style==="p"?"":style);
 const texte=t.replace(/ (?=[?!:;%»])/g,"\u00a0").replace(/« /g,"«\u00a0");
 const emphase=texte.match(/^(?:\*\*(.+?)\*\*|((?:À retenir|À essayer \d+|Corrigé|Pour retenir|La phrase entière)\.))\s*(.*)$/);
 if(emphase){
  el.append(element("strong",emphase[1]||emphase[2])," "+emphase[3]);
  if(texte.startsWith("À retenir."))el.classList.add("note")
 }else el.textContent=texte;
 return el
}
function chapitre(n,t){
 const a=lien(adresse(volume,n),undefined,"chapitre");
 a.append(element("span",t),element("small","p. "+n+" →"));return a
}
function sommaire(v,dest){
 const debuts=Object.keys(v.parties).map(Number);
 const demarrer=volume==="maths"?3:debuts.find(n=>n>2);
 dest.append(paragraphe(v.public+".","legende"),chapitre(demarrer,"Commencer la lecture"));
 const dernier=lireMemoire(cle(volume)+"-page",0);
 if(valide(dernier)&&dernier>2)dest.append(chapitre(dernier,"Reprendre ma lecture"));
 if(volume==="maths"){
  dest.append(element("h2","Trois parcours à votre rythme"));
  for(const [n,t] of [[3,"Reprendre les bases · I à III"],[30,"Analyser des données · III à VI"],[65,"Lire un article d’IA · V à IX"],[153,"Tester sa lecture"]])dest.append(chapitre(n,t))
 }
 dest.append(lienCahier(),element("h2","Sommaire"));
 for(const [i,n] of debuts.entries()){
  if(n<=2)continue;
  const suivant=debuts[i+1]||v.pages.length+1;
  const sections=(v.sections||[]).filter(([niveau,,num])=>niveau===2&&n<=num&&num<suivant);
  dest.append(chapitre(n,v.parties[n]));
  if(sections.length){
   const suite=element("details",undefined,"sections");
   suite.append(element("summary",sections.length>1?sections.length+" sections":"1 section"));
   for(const [,t,num] of sections)suite.append(chapitre(num,t));
   dest.append(suite)
  }
 }
 dest.append(chapitre(1,"Couverture et présentation"))
}
function lectureWeb(v,p){
 const dest=$("contenu");dest.replaceChildren();
 if(p.n===2){sommaire(v,dest);return}
 if(p.n===1&&volume!=="maths"){
  dest.append(illustration(v.couverture,v.titre),chapitre(2,"Ouvrir le sommaire"));return
 }
 let liste;
 for(const [indice,[type,a,b,c,d,alt]] of p.flux.entries()){
  if(type!=="li")liste=null;
  switch(type){
   case "p":case "note":case "legende":dest.append(paragraphe(a,type));break;
   case "h":dest.append(element("h2",a));break;
   case "li":
    if(!liste){liste=element("ul");dest.append(liste)}
    liste.append(element("li",a));break;
   case "tableau":{
    const zone=element("div",undefined,"tableau"),table=element("table");
    zone.tabIndex=0;
    zone.setAttribute("role","region");zone.setAttribute("aria-label","Tableau · "+p.t);
    const corps=table.createTBody();
    for(const [i,ligne] of a.entries()){
     const entete=i===0&&a.length>1;
     const tr=(entete?table.createTHead():corps).insertRow();
     for(const texte of ligne){
      const td=element(entete?"th":"td",texte);
      if(entete)td.scope="col";
      tr.append(td)
     }
    }
    zone.append(table);dest.append(zone);break
   }
   case "code":dest.append(element("pre",a));break;
   case "math":{
    const eq=element("div",undefined,"formule");eq.append(mathml(a));eq.tabIndex=0;
    eq.setAttribute("aria-label","Formule mathématique");dest.append(eq);break
   }
   case "visuel":dest.append(illustration(p.image,alt||"Formule originale, page "+p.n,[a,b,c,d],null,p.lectures?.[indice]));break;
   case "svg":dest.append(illustration(a,b,null,c));break;
   case "ref":{
    const ref=element("section",undefined,"reference");
    ref.append(lien(b,a+" ↗"),element("p",c),lien(adresse(volume,d),"Revenir au calcul · p. "+d));dest.append(ref);break
   }
   case "mot":case "symbole":{
    const ligne=element("div",undefined,"terme"),sym=type==="symbole";
    if(sym)ligne.append(mathml(a));
    ligne.append(element("span",sym?b:a));
    for(const n of (sym?[c]:[b,c]))if(n)ligne.append(lien(adresse(volume,n),"p. "+n));
    dest.append(ligne);break
   }
   case "lien":dest.append(chapitre(a,b));break
  }
  if(p.schema?.apres===indice){
   const {chemin,description}=p.schema;
   const dessin=illustration(chemin,description,null,guideImage(chemin).question);
   dessin.classList.add(p.schema.detaille?"schemaDetaille":"schemaBref");
   dest.append(dessin);
   liste=null
  }
 }
 if(volume==="maths"){
  const id=films.findIndex(([n])=>n===p.n);
  if(id>=0)dest.append(animation(id));
  if(p.n===265){
   dest.append(element("h2","Quatre expériences à parcourir image par image"));
   for(const [n,t] of films)dest.append(chapitre(n,t))
  }
 }
}
let observateur;
function reperes(v,p){
 const plan=$("plan"),parents=$("parents"),liens=$("raccourcis");
 plan.replaceChildren();parents.replaceChildren();liens.replaceChildren();
 observateur?.disconnect();
 const titres=[...$("contenu").querySelectorAll("h2")];
 if(titres.length>1){
  plan.append(element("h2","Sur cette page"));
  observateur=new IntersectionObserver(entrees=>{
   for(const e of entrees)if(e.isIntersecting){
    for(const a of plan.querySelectorAll("a"))a.classList.toggle("actif",a.dataset.id===e.target.id)
   }
  },{rootMargin:"-155px 0px -45% 0px"});
  titres.forEach((titre,i)=>{
   titre.id="titre-"+(i+1);
   const a=lien(adresse(volume,p.n)+"&section="+(i+1),titre.textContent);
   a.dataset.id=titre.id;plan.append(a);observateur.observe(titre)
  })
 }
 if(p.parents?.length){
  parents.append(element("h2","Prérequis"));
  for(const [n,t] of p.parents)parents.append(lien(adresse(volume,n),t+" · p. "+n))
 }
 liens.append(element("h2","Accès directs"));
 const entrees=volume==="maths"?[[2,"Parcours"],[221,"Symboles"],[223,"Index"],[226,"Références"],[231,"Défis"],[281,"Atlas des erreurs"],[289,"Figures"],[291,"Corrigés"]]:
  Object.entries(v.parties).filter(([,t])=>/sommaire|^glossaire|index thématique|références citées|^laboratoires/i.test(t));
 for(const [n,t] of entrees)liens.append(lien(adresse(volume,n),t))
}
function lienDansLeTexte(url,t){
 if(t.length<5||t.length>=120||!url.startsWith("http"))return false;
 const libelle=t.replace(/ (?=[?!:;%»])/g,"\u00a0").replace(/(?<=\w)'(?=\w)/g,"’");
 for(const node of $("contenu").querySelectorAll("p,li,td")){
  if(node.children.length)continue;
  const i=node.textContent.indexOf(libelle);
  if(i<0)continue;
  const texte=node.textContent;
  node.replaceChildren(texte.slice(0,i),lien(url,libelle),texte.slice(i+libelle.length));
  return true
 }
 return false
}
function renvois(p){
 const nav=$("aides"),refs=$("ressources"),zones=$("zones");
 nav.replaceChildren();refs.replaceChildren();zones.replaceChildren();$("experiences").replaceChildren();
 const vus=new Set();
 const ajout=(url,t)=>{const u=interne(url,volume);nav.append(lien(u,t,"action"));vus.add(u)};
 for(const [source,f] of Object.entries(figures)){
  if(p.n===Number(source)||p.n===f.planche){
   $("experiences").append(experience(source,f));
   ajout(adresse(volume,p.n)+"&essai="+source,["Faire varier le rang","Essayer un pas","Changer le délai","Changer le trafic"][f.id])
  }
 }
 for(const [t,url] of Object.entries(p.aides||{}))ajout(url,t);
 for(const a of $("contenu").querySelectorAll("a"))vus.add(a.getAttribute("href"));
 for(const [url,t,x,y,w,h] of p.liens){
  const u=interne(url,volume),a=lien(u);
  a.title=t;a.setAttribute("aria-label",t);
  Object.assign(a.style,{left:x+"%",top:y+"%",width:w+"%",height:h+"%"});
  zones.append(a);
  if(vus.has(u)||volume==="maths"&&(y<6||y>94))continue;
  if(u.startsWith("#v=")){
   const param=new URLSearchParams(u.slice(1)),n=Number(param.get("p")),v=param.get("v");
   if(volume==="maths"&&p.parents?.some(([num])=>num===n))continue;
   if(p.n===2&&v===volume&&volume!=="maths")continue;
   const dest=catalogue[v]?.pages[n-1];
   if(dest)refs.append(lien(u,(v===volume?"":libelles[v][0]+" · ")+dest.t+" · p. "+n))
  }else if(!lienDansLeTexte(u,t))refs.append(lien(u,t+(u.startsWith("http")?" ↗":"")));
  vus.add(u)
 }
 if(refs.childElementCount>8){
  const details=element("details");
  details.append(element("summary","Renvois et références ("+refs.childElementCount+")"),...refs.children);
  refs.append(details)
 }else if(refs.childElementCount)refs.prepend(element("h2","Renvois et références"));
 if(p.carte){
  $("carte").querySelector("p").textContent=p.carte[0];
  $("carte").querySelector("details").open=false;
  $("carte").querySelector("div").textContent=p.carte[1]
 }
 $("carte").hidden=!p.carte
}
let papier=lireMemoire("lgir-papier",false)===true;
function mode(actif){
 papier=actif;
 $("contenu").hidden=actif;$("plan").hidden=actif;
 $("cadre").hidden=!actif||!$("absent").hidden;
 $("taille").hidden=actif;$("zoom").hidden=!actif;
 $("web").setAttribute("aria-pressed",String(!actif));$("papier").setAttribute("aria-pressed",String(actif));
 if(actif)$("cadre").scrollLeft=0
}
$("web").onclick=()=>{mode(false);memoriser("lgir-papier",false)};
$("papier").onclick=()=>{mode(true);memoriser("lgir-papier",true)};
let taille=Number(lireMemoire("lgir-taille",0))||0;
function dimension(n){
 taille=Math.min(4,Math.max(-2,n));
 document.documentElement.style.setProperty("--taille",(1.18+taille*.1)+"rem");
 $("reduire").disabled=taille<=-2;$("grossir").disabled=taille>=4
}
dimension(taille);
$("reduire").onclick=()=>{dimension(taille-1);memoriser("lgir-taille",taille)};
$("grossir").onclick=()=>{dimension(taille+1);memoriser("lgir-taille",taille)};
$("zoom").onchange=()=>{$("feuille").style.width=parseInt($("zoom").value,10)+"%"};
function direction(n){if(valide(n))location.hash=adresse(volume,n)}
function afficher(){
 if($("loupeImage").open)$("loupeImage").close();
 const hash=location.hash.slice(1);
 if(["","collection","parcours","volumes","principal"].includes(hash)){
  $("lecteur").hidden=true;$("accueil").hidden=false;
  document.title=collection+" · Jean-Pierre Morard";
  $("bibliotheque").setAttribute("aria-current","page");
  accueil();
  const reprise=lireMemoire("lgir-derniere",null);
  if(reprise&&Object.hasOwn(catalogue,reprise.id)&&Number.isInteger(reprise.n)&&catalogue[reprise.id].pages[reprise.n-1]){
   $("debut").href=adresse(reprise.id,reprise.n);
   $("debut").lastChild.textContent="Reprendre la lecture";
   $("debut").title=libelles[reprise.id][0]+" · p. "+reprise.n
  }
  if(hash==="parcours"||hash==="volumes")$(hash).scrollIntoView();
  else window.scrollTo(0,0);
  return
 }
 const param=new URLSearchParams(hash);
 const id=Object.hasOwn(catalogue,param.get("v"))?param.get("v"):"maths";
 const change=volume!==id;
 const v=catalogue[id];volume=id;pages=v.pages;parties=v.parties;figures=v.figures||{};
 $("lecteur").hidden=false;$("accueil").hidden=true;$("bibliotheque").removeAttribute("aria-current");
 let n=Number(param.get("p")||2);
 if(!valide(n)){n=2;$("alerte").textContent="Cette page n’existe pas. Le sommaire est ouvert."}
 else if(stockage)$("alerte").textContent="";
 page=n;const p=pages[n-1];
 if(change){
  $("parties").replaceChildren(new Option("Tous les chapitres",""));
  for(const [num,t] of Object.entries(parties))$("parties").add(new Option(t,num));
  $("volume").value=id;$("total").textContent="/ "+pages.length;$("numero").max=pages.length;
  $("retourSommaire").textContent=libelles[id][0];$("retourSommaire").href=adresse(id,2);
  $("recherche").value="";signets(false)
 }
 $("numero").value=n;$("prec").disabled=n===1;$("suiv").disabled=n===pages.length;
 // La navigation emploie la position dans le PDF. L’édition imprimée exclut parfois la couverture.
 const repere=p.folio&&p.folio!==n?" · Imprimé p. "+p.folio+" · PDF":"";
 $("position").textContent=(n===2?v.titre:parties[p.part]===p.t?libelles[id][0]:parties[p.part])+(repere||" ·")+" p. "+n;
 $("titre").textContent=(n===2&&id==="maths"?"Sommaire et parcours":p.t).replace(/ (?=[?!:;%»])/g,"\u00a0");
 document.title=p.t+" · p. "+n+" · "+libelles[id][0];
 $("secours").href=$("pdf").href=v.pdf+"#page="+n;
 for(const [nom,dest,lib] of [["avant",n-1,"← Page "],["apres",n+1,"Page "]]){
  const a=$(nom);a.hidden=!valide(dest);a.replaceChildren();
  if(!a.hidden){
   a.href=adresse(id,dest);a.append(element("small",lib+dest+(nom==="apres"?" →":"")),pages[dest-1].t)
  }else a.removeAttribute("href")
 }
 $("texte").textContent=p.txt;$("transcription").open=false;
 $("absent").hidden=true;
 $("image").alt="Page "+n+" · "+p.t+". Texte extrait disponible sous la page.";
 $("image").src=p.image;
 if(!param.has("essai")&&!param.has("section"))mode(papier);
 else mode(false);
 lectureWeb(v,p);reperes(v,p);renvois(p);
 if(n!==2){
  memoriser(cle(id)+"-page",n);memoriser("lgir-derniere",{id,n})
 }
 etoile();selection();
 const essai=$("essai-"+param.get("essai")),section=$("titre-"+param.get("section"));
 if(essai){
  essai.scrollIntoView({block:"start"});essai.querySelector("input").focus({preventScroll:true})
 }else if(section){
  section.scrollIntoView({block:"start"});section.tabIndex=-1;section.focus({preventScroll:true})
 }else{
  window.scrollTo(0,0);
  if(!mobile.matches&&document.activeElement?.closest("#panneau"))return;
  $("titre").focus({preventScroll:true})
 }
}
$("image").onerror=()=>{$("absent").hidden=false;$("cadre").hidden=true;$("transcription").open=true};
$("image").onload=()=>{$("cadre").hidden=!papier};
$("prec").onclick=()=>direction(page-1);
$("suiv").onclick=()=>direction(page+1);
$("saut").onsubmit=e=>{
 e.preventDefault();
 const n=Number($("numero").value);
 if(!valide(n)){
  $("alerte").textContent="Saisissez un numéro de page entre 1 et "+pages.length+".";
  $("numero").focus();$("numero").select();return
 }
 if(stockage)$("alerte").textContent="";
 direction(n);$("numero").blur()
};
document.addEventListener("keydown",e=>{
 const ouvert=document.querySelector("dialog[open]");
 if(ouvert){
  if(e.key==="Escape"){e.preventDefault();ouvert.close()}
  return
 }
 if(e.key==="Escape"&&$("panneau").classList.contains("ouvert")){menu(false);return}
 if(e.altKey||e.ctrlKey||e.metaKey||e.target.matches("input,select,textarea"))return;
 if(e.key==="/"){e.preventDefault();ouvrirDialogue();return}
 if($("lecteur").hidden||$("panneau").classList.contains("ouvert"))return;
 if(e.key==="ArrowLeft")direction(page-1);
 if(e.key==="ArrowRight")direction(page+1)
});
document.addEventListener("click",e=>{
 const a=e.target.closest('a[href^="#"]');
 if(!a||e.ctrlKey||e.metaKey)return;
 if(a.id==="eviter"){e.preventDefault();$("principal").focus();return}
 if(a.hash===location.hash){e.preventDefault();afficher()}
});
window.addEventListener("hashchange",afficher);
compteur();afficher();
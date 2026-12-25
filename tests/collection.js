window.bench=(name,computer)=>{
 start();ai=computer;o=1;t=3;m=20;phase='main';acting=null
 const c=n=>{if(!index.has(n))throw Error(n);return index.get(n)}
 const h=me().hero,f=foe().hero,p=me(),r=(...ns)=>p.reserve=ns.map(c),hasUnit=n=>U.find(w=>N(w)===n)
 p.h=[];r();f.x=7
 const site=(x,n)=>S[x]={i:1,owner:1,x,c:c(n),born:t-2}
 for(const x of [0,1,2,3,4,7])site(x,'Avalon')
 const target=(n,x=2)=>spawn(o,x,n)
 const use=(label,v=h)=>{
 const ops=options(v),op=ops.find(q=>q.label.startsWith(label))
 if(!op)throw Error('missing '+label+' '+ops.map(a=>a.label).join('|').slice(0,120))
 if(computer){for(const q of abilityAI(op,v)){}}
 else op.run()
 }
 const direct=(n,w)=>{const spec=magic(c(n));if(!spec.list.includes(w))throw Error('no target');spec.fn(w)}
 const g='Ghoul',hy='Horrible Hybrids',b='Wild Boars'
 const play=(n,x=2)=>playSite(c(n),x)
 const pair={'Ancient Thaw':'Polar Bears','Peculiar Port':hy,'Forlorn Keep':'Penitent Knight','Forsaken Crypt':g,'Molten Maar':'Hellhounds','Troubled Town':'Eltham Townsfolk'}[name]
 if(pair){r(pair);play(name);const w=hasUnit(pair);return !!w&&!p.reserve.length&&(name!=='Ancient Thaw'||off(w)&&w.p===2)}
 switch(name){
 case 'Bouldermaw':r('Rolling Boulder');play(name);use('Bouldermaw');return items.length===1&&!p.reserve.length&&m===15
 case 'Bureau of Occult Control':site(0,name);r(g);m=3;play('Forsaken Crypt');if(!p.reserve.length)return false;m=4;play('Forsaken Crypt');return !!hasUnit(g)&&m===0
 case 'Consecrate':r('Consecrated Ground');direct(name,h);return S[2].ward&&N(S[2])==='Consecrated Ground'
 case 'Desecrate':r('Desecrated Ground');const ev=target(g);S[2].i=0;direct(name,ev);return N(S[2])==='Desecrated Ground'&&foe().hp===17
 case 'Elder Ruins':site(2,name);r('Shoggoth');target(g);use(name);return !hasUnit(g)&&hasUnit('Shoggoth')?.z===1
 case "Erik's Curiosa":r(g);setItem(c(name),h);use('Rip Curiosa');return p.h[0]?.n===g&&!items.length
 case 'Ersatz Platz':site(2,name);r('Peculiar Port');use(name);return N(S[2])==='Peculiar Port'&&h.tap
 case 'Estranged Loner':r(hy);target(name).dead=true;clean();return !!hasUnit(hy)
 case 'Gilman House':site(2,name);r(hy);const u=target('Arctic Fox');use(name);return N(u)===hy
 case 'Harvest Festival':r('Eltham Townsfolk','Serava Townsfolk');direct(name,S[2]);return U.length===4&&!p.reserve.length
 case 'Imposter':h.c=c(name);r('Ironclad');use('Mask');hit(h,2);if(h.disguise!=='Ironclad')return false;hit(h,3);return !h.disguise&&p.hp===19
 case 'Legion of Gall':foe().reserve=[c(g),c(g)];genesis(target(name));return !foe().reserve.length
 case 'Monstermorphosis':r(hy);const w=target('Arctic Fox');direct(name,w);t+=2;beginTurn();return N(w)===hy
 case 'Release the Hounds':r('Hellhounds');direct(name,h);return hasUnit('Hellhounds')?.sick===0
 case 'Silver Bullet':r('Arctic Fox');setItem(c(name),h);use(name);return h.tap&&!!hasUnit('Arctic Fox')&&!items.length
 case 'The Malleus Maleficarum':r('Fireball','Fireball');setItem(c(name),h);use(name);return p.reserve.length===1&&foe().hp===16&&!options(h).some(q=>q.label.startsWith(name))
 case 'Those Who Linger':r(g);target(name).dead=true;clean();hasUnit(g).dead=true;clean();return !!hasUnit('Skeleton')
 case 'Toolbox':r(b);setItem(c(name),h);use(name);return !!hasUnit(b)&&!items.length
 case 'Trade Encampment':p.h=[c('Toolbox')];r('Rolling Boulder');play(name);return p.h[0].n==='Rolling Boulder'&&p.reserve[0].n==='Toolbox'
 case 'Young Master Damion':r(g,g);let dam=target(name);genesis(dam);let min=hasUnit(g);min.d=12;clean();if(!alive(min))return false;dam.x=18;clean();return !alive(min)&&U.filter(w=>N(w)===g).length===1
 }
}

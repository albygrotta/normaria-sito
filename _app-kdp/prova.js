// node _app-kdp/prova.js — controlla i conti fiscali con casi fatti a mano
const fs=require('fs'),assert=require('assert');
const h=fs.readFileSync(__dirname+'/index.html','utf8'),src=h.match(/<script id="calc">([\s\S]*?)<\/script>/)[1];
const {tasse,contributi,costo,DEF,PAR,irpef}=new Function(src+';return{tasse,contributi,costo,DEF,PAR,irpef}')();
const P=PAR[2026],t=(r,R,s,c={})=>Object.fromEntries(tasse(r,2026,R,s,{...DEF,...c})),ok=(a,b,m)=>assert(Math.abs(a-b)<.02,`${m}: ${a} invece di ${b}`);
// contributo minimo commercianti e artigiani 2026, circolare INPS 14/2026
ok(contributi('com',0,P),4611.64,'minimo commercianti');ok(contributi('art',0,P),4521.36,'minimo artigiani');
// 20.000 di royalties, dipendente con 40.000: 15.000 imponibili, 10.000 al 33% e 5.000 al 43%, più detrazioni perse 1910*10000/22000
let v=t('aut',20000,[],{tipo:'dip',altri:40000,addiz:2});ok(v.IRPEF,3300+2150+868.18,'IRPEF dipendente');ok(v.Addizionali,300,'addizionali');
// senza altri redditi: imponibile 15.000 = 3.450 lordi meno 500+765*13000/22500
ok(t('aut',20000,[]).IRPEF,3450-942,'IRPEF senza altri redditi');
ok(t('aut',20000,[],{u35:true}).IRPEF,12000*.23-(500+765*16000/22500),'under 35');
// forfettario gestione separata: 20.000*67%=13.400
v=t('for',20000,[],{inps:'sep'});ok(v['Contributi INPS'],3493.38,'INPS separata');ok(v['Imposta sostitutiva 15%'],(13400-3493.38)*.15,'sostitutiva');
ok(t('for',20000,[],{inps:'com'})['Contributi INPS'],4611.64*.65,'riduzione 35%');
// ordinaria: IVA scorporata dalle spese
v=t('ord',20000,[{eur:6100,iva:'inc'}],{inps:'no',tipo:'dip',altri:60000,addiz:0});ok(v.IRPEF,15000*.43,'ordinaria');
// agente: tasse solo sul liquidato
v=t('age',20000,[{eur:5000,iva:'esc'}],{tipo:'dip',altri:60000,addiz:0,quota:400});ok(v['Commissione agente'],2400,'commissione');ok(v.IRPEF,12600*.75*.43,'agente');
ok(t('age',120000,[],{quota:0})['Commissione agente'],7500,'scaglioni commissione');
const s={eur:100,iva:'esc'};ok(costo(s,'for',DEF),122,'reverse charge');ok(costo(s,'ord',DEF),100,'IVA neutra');ok(costo({eur:122,iva:'inc'},'aut',DEF),122,'IVA già pagata');
for(const[g,x]of[['aut',100],['for',122],['ord',100],['age',100]])ok(costo({eur:100,iva:'ric'},g,DEF),x,'ricevuta estera '+g);
console.log('conti ok');

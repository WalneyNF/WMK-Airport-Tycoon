/* WMK — original educational instruments, no external traffic data. */
(function(g){'use strict';
const groups={approach:'Chegadas',landing:'Chegadas',exit:'Solo',taxiin:'Solo',service:'Solo',push:'Solo',taxiout:'Partidas',takeoff:'Partidas',cross:'Helicópteros'};
function snapshot(s){return s.planes.map(p=>({id:p.id,model:p.flight?.model||'—',origin:p.flight?.origin||'—',destination:p.flight?.destination||'—',group:groups[p.phase]||'Outros',phase:p.phase,x:p.x,y:p.y,z:p.z,heading:p.heading||0,speed:p.speedKt||0,active:p.active,asked:p.asked}));}
function project(p,zoom){return [350+(p.x-500)*zoom*.55,190+(p.y-260)*zoom*.55];}
function messages(s,ch){return s.log.filter(m=>ch==='todos'||m.channel===ch);}
const api={snapshot,project,messages};if(typeof module!=='undefined')module.exports=api;else g.WMKSystems=api;
})(globalThis);

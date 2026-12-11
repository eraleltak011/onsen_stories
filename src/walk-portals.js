import {passageThreshold,passageTo} from './bath-passage.js';
import {arrivingAt} from './facilities.js';

// The map's real doors and the bath's return thresholds share one walk rule.
// Boarding remains a deliberate action (a stop can also be used for timetables).
export function walkPortal(room,spot,rooms){
 if(!spot||room.startsWith('lab-'))return null;
 let to=spot.room;
 if(!to&&room!=='entry'&&spot.id===passageThreshold(room))to=passageTo(room);
 if(!to||to===room||!Object.hasOwn(rooms,to)||(room==='station'&&to==='town'))return null;
 return {to,arrive:arrivingAt(to,room)};
}
export function walkPortalAt(room,spots,cell,rooms){
 if(!cell)return null;
 for(const spot of spots){
  if(spot.at[0]!==cell[0]||spot.at[1]!==cell[1])continue;
  const portal=walkPortal(room,spot,rooms);if(portal)return portal;
 }
 return null;
}
// Which way a door leads out of the room, from where it sits on the grid: doors on the front row
// lead down, back-row doors up, side doors left/right. Interior doors (stairwells, escalators) are
// set into the back of the floor, so they lead up.
export function exitDirection(map,spot){
 if(spot.out)return spot.out; // a map can say which way a door leads when the grid can't (a lane off the pavement)
 const [c,r]=spot.at;
 if(r>=map.rows-1)return 'down';
 if(r<=0)return 'up';
 if(c<=0)return 'left';
 if(c>=map.cols-1)return 'right';
 return 'up';
}

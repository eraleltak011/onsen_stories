// 世間話: townsfolk say something new the second and third time you talk to them, then keep
// a small rotation. Counted per person in flags talk.<id> (number of chats, capped).
// Friends (gifts.js) and today's request take over where they apply; this is the plain chat.
export const MORE=Object.freeze({
 tama:{day:['湯屋のおじいさん、昔は県道のバスの運転手だったんだって。','スーパーの三浦さん、牛乳の棚だけはいつもぴかぴかにしてるの。'],night:['夜の県道って、自販機の灯りがやけにきれいに見えるね。']},
 sei:{day:['サウナは三セットまで。それ以上は、のぼせるだけ。','水風呂のあとに中庭で座ると、頭がしんとするんだ。'],night:['鳥居の向こうが、たまに夕焼けのまま止まって見えるんだよな。']},
 mugi:{day:['あじさいの色は土で変わるんだって。だから毎年ちょっとずつ違うの。','リユース店の井上さんに、古い如雨露をもらったんだ。'],night:['夜露が降りると、花壇の匂いが濃くなるよ。']},
 gen:{day:['お稲荷さんの鳥居、夕方にくぐると戻ってこられないって昔は言ったもんだ。','リユース店に、骨の長い朱い番傘が入ったらしいぞ。'],night:['踏切の音がしたって？ この町に線路はないはずだがな。']},
 driver:{day:['中央駅まで、田んぼの間を十二分。いちばん好きな区間なんだ。','降車ボタンは押さなくても止まるけど、押すとうれしい。'],night:['最終便のあと、湯屋で一番風呂……じゃなくて、しまい湯。']},
 yori:{day:['丸パンは朝七時と、夕方四時に焼き上がるよ。','牛乳と丸パン、いっしょに買う人が一番多いの。'],night:['閉店間際の売り場って、ちょっと秘密基地みたい。']},
 natsu:{day:['カレーの日は、スーパーに来るだけでうれしくなる。','じゃがいもは小さいほうが、煮くずれしないんだよ。'],night:['夕飯のあとに湯屋に行くのが、いちばんの贅沢。']}
});
const CAP=99;
export const talks=(state,id)=>{const n=state.flags.get('talk.'+id,0);return Number.isInteger(n)&&n>0?n:0;};
/** Count one more chat; returns how many there have been before this one. */
export function countTalk(state,id){
 const n=talks(state,id);
 if(/^[a-z0-9-]+$/.test(id))state.flags.set('talk.'+id,Math.min(CAP,n+1));
 return n;
}
/** The plain line for the nth chat (0 = first time). */
export function chatLine(bio,tone,n){
 const more=MORE[bio.id],night=tone==='night';
 const base=night?bio.nightLine:bio.line;
 const extra=more?.[night?'night':'day']??[];
 if(!n||!extra.length)return base;
 const all=[base,...extra];
 return all[n%all.length];
}

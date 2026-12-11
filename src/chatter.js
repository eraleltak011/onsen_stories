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

// The named people (cast.js). First, a line that notices how things are (a tab at the
// 番台, a warm face, a new umbrella in stock...); otherwise their usual line, then a rotation.
export const CAST_MORE=Object.freeze({
 keeper:['この湯屋はな、わしの親父の代から薪で沸かしとった。今はガスだがな。','脱衣所のかごは、右から三番目が一番新しい。','お稲荷さんの鳥居、夕方は近寄らんほうがいいって、昔はよく言ったもんだ。'],
 senpai:['休憩所の障子、張り替えたばかりなの。光がやわらかいでしょ。','私、サウナは二セット派。三セット目は、だいたい寝ちゃう。'],
 kouhai:['洗い場の桶、ぜんぶ数えたら三十二個ありました！','番台のおじいさん、怒ると怖いけど、ほんとは優しいんですよ。'],
 shopkeeper:['フルーツ牛乳は、夏だけ置いてるの。','お土産の手ぬぐい、柄は全部で五種類。'],
 grocer:['朝いちばんの野菜は、農家さんが直接持ってきてくれるの。','うちの紙袋、ちょっと丈夫なのよ。'],
 farmer:['田んぼの水、今朝は冷たかった。秋が近いね。','湯屋の煙突の煙で、だいたいの時間がわかるんだ。'],
 thrift:['ラジオのつまみ、回しすぎると昔の放送が混ざるんだ。','傘はね、骨を一本ずつ確かめてから並べてるよ。'],
 stationer:['夜勤明けは、駅ビルの焼き菓子の匂いがたまらないんです。','改札の上の時計、一分だけ進めてあるんです。内緒ですよ。']
});
const yenText=n=>n.toLocaleString('ja-JP')+'円';
/** A line that notices the hero's state, or ''. ctx: {tab, warm, calm, cleared, umbrella, yen} */
export function noticeLine(id,ctx={}){
 if(id==='keeper'&&ctx.tab)return 'ツケが'+yenText(ctx.tab)+'あるぞ。まあ、急がんでいい。';
 if(id==='keeper'&&ctx.warm)return 'いい顔色だ。湯冷めせんうちに帰りな。';
 if(id==='senpai'&&ctx.calm)return 'ととのったって顔してる。いいね、それ。';
 if(id==='senpai'&&ctx.warm)return 'あ、ぽかぽかの顔。牛乳、冷えてるよ。';
 if(id==='kouhai'&&ctx.warm&&!ctx.calm)return 'サウナ、水風呂、外でひと休み。この順番が「ととのう」らしいですよ！';
 if(id==='thrift'&&ctx.umbrella==='navy'&&ctx.yen>=800)return '裏のお稲荷さんの方へ行くなら、傘を見ていきなよ。朱いのが入ったんだ。';
 if(id==='farmer'&&ctx.cleared)return 'お稲荷さんの鳥居、最近は静かだねえ。誰かが何かしてくれたのかな。';
 return '';
}
/** usual: the cast line for the time of day; n: chats before this one. */
export function castChat(id,usual,n,ctx={}){
 const notice=noticeLine(id,ctx);
 if(notice&&n%2===1)return notice; // every other chat, so their usual talk still comes round
 const more=CAST_MORE[id]??[];
 if(!n||!more.length)return notice||usual;
 const all=[usual,...more];
 return all[n%all.length];
}

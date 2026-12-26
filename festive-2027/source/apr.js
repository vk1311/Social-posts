const {card,jj}=require('./lib.js');
const P=process.env.PHOTOS||'/tmp/w/photos';
module.exports={
'jj-0415':{slides:[jj(P+'/marigold.jpg','center','Happy <em>Ram Navami</em>','રામ નવમીની હાર્દિક શુભેચ્છાઓ','Wishing you and your family peace and good health.')]},
'jj-0419':{slides:[jj(P+'/lotus.jpg','center','Happy <em>Mahavir Janma Kalyanak</em>','મહાવીર જન્મ કલ્યાણકની હાર્દિક શુભેચ્છાઓ','Wishing you peace and kindness.')]},
};

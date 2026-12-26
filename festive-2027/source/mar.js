const {card,jj}=require('./lib.js');
const P=process.env.PHOTOS||'/tmp/w/photos';
module.exports={
'jj-0310':{slides:[jj(P+'/crescent.jpg','50% 78%','<em>Eid Mubarak</em>','ઈદ મુબારક','Wishing you and your family peace and happiness.')]},
'jj-0323':{slides:[jj(P+'/gulal.jpg','center','Happy <em>Holi and Dhuleti</em>','હોળી-ધુળેટીની હાર્દિક શુભેચ્છાઓ','Wishing you a day full of colour.')]},
};

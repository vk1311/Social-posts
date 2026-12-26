# Writes CALENDAR-2027.md and calendar-2027.csv. Each row: when the day is, who it is for, what to post, when.
import csv,datetime as D,collections
S=dict(
IN=('India, central government holiday order for 2027 (copy of the official PDF)','https://www.gconnect.in/gc22/wp-content/uploads/2026/07/Holiday-list-2027.pdf'),
GJ=('Gujarat government 2027 holiday notification, list','https://www.sarkarijobs.com/government-holidays/india-2027/gujarat/'),
UK=('GOV.UK bank holidays','https://www.gov.uk/bank-holidays'),
US=('US federal holidays, OPM','https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/'),
CA=('Canada Holidays, by province','https://canada-holidays.ca/api/v1/holidays?year=2027'),
NS=('Nova Scotia paid holidays and retail closing days','https://novascotia.ca/lae/employmentrights/holidaychart.asp'),
SCH=('Nova Scotia school calendar 2026-27','https://www.ednet.ns.ca/docs/schoolcalendar-2026-27-en.pdf'),
CN=("China's State Council notice on 2027 holidays",'https://www.gov.cn/zhengce/content/202611/content_7085101.htm'),
HK=('Hong Kong Observatory lunar calendar 2027','https://www.hko.gov.hk/en/gts/time/calendar/text/files/T2027e.txt'),
FC=('Fiqh Council of North America calendar','https://fiqhcouncil.org/calendar/'),
MO=('CCOHS, National Day of Mourning','https://www.ccohs.ca/events/mourning/'),
WG=('GOV.UK wage rates from April 2027','https://www.gov.uk/national-minimum-wage-rates'),
PE=('CFIB on the PEI rate for April 1, 2027','https://www.cfib-fcei.ca/en/media/pei-minimum-wage-rises-to-17.30-remains-highest-in-atlantic-canada'),
MD=("US law: second Sunday in May",'https://www.law.cornell.edu/uscode/text/36/117'),
QC=('CCQ, Quebec construction holiday','https://www.ccq.org/en/avantages-sociaux/dates-conges-vacances'),
SB=('BDC Small Business Week','https://www.bdc.ca/en/small-business-week'),
HE=('Hebcal, 2027','https://www.hebcal.com/holidays/2027'),
CR=('CRA public holidays (fixed date each year)','https://www.canada.ca/en/revenue-agency/services/tax/public-holidays.html'),
VA=('Veterans Affairs Canada','https://www.veterans.gc.ca/eng/remembrance/get-involved/remembrance-day'),
GD=('India, Ministry of Education note on Foundation Day','https://dsel.education.gov.in/sites/default/files/update/pib_1921253.pdf'),
KD=('Vikaspedia, Government of India portal','https://vikaspedia.in/agriculture/agri-directory/important-days/national-farmers-day'),
)
# date, brand, day, post on, sources, kind, why, idea, note
R=[l.split('|') for l in '''
2027-02-06|Waypoint|Lunar New Year|2027-01-25|CN HK|useful|Shops and makers who buy from China wait on suppliers who close for the holiday.|Your supplier is about to go quiet for nine days: four questions to send this week.|Official break in China: February 5 to 13.
2027-02-06|NeatBookings|Lunar New Year|2027-01-26|HK CN|useful|Many families get a haircut before the new year, so chairs fill up the week before.|Everyone wants a haircut by Friday: open a few extra times on one day, not your whole week.|Same moon, other names: Seollal in Korea, Tet in Vietnam.
2027-02-08|Staffkin|Ramadan begins|2027-01-29|FC|useful|Shifts and breaks change for people who fast from dawn to sunset.|Somebody on your team may be fasting: three easy things to offer.|Depends on the moon. February 8 in North America; February 9 in some countries.
2027-02-11|JJ Pumps|Vasant Panchami|2027-02-11|IN|greeting|It welcomes spring, when mustard fields turn yellow.|A warm wish with yellow mustard fields.|
2027-02-15|Staffkin|Family Day, Heritage Day, Louis Riel Day, Islander Day|2027-02-05|CA NS US|useful|One Monday, four names, and in some places it is a normal work day.|Same Monday, four names. Is it a paid day off where you work?|Also Presidents' Day in the US, where it is not a required day off.
2027-02-15|NeatBookings|Family Day weekend|2027-02-04|CA NS|useful|One closed Monday can still get booked if nobody tells the calendar.|Closed on Monday the 15th? Tell the calendar before somebody books it.|
2027-02-15|Keegix|Family Day and Presidents' Day weekend|2027-02-08|CA US|useful|Families pack a car for three nights and guess what is already there.|"Don't pack it. We have it." A short list that saves a whole trunk.|
2027-03-08|Keegix|March break, Nova Scotia|2027-02-26|SCH|useful|A week of children, and at least one wet day.|It's raining, and it's only Tuesday: write down the wet-day plan.|Nova Scotia: March 8 to 12. Other places have other weeks.
2027-03-10|Waypoint|Eid al-Fitr|2027-02-26|FC IN GJ|useful|Bakers, tailors and sweet shops take most orders in the last two weeks.|The Eid orders are in five different chats: four lines that make one clean order.|Depends on the moon. March 9 in North America, March 10 on India's list.
2027-03-10|Staffkin|Eid al-Fitr|2027-03-01|FC IN|useful|Staff need a day off, but nobody can name the exact day yet.|How do you book a day off when the moon picks the day?|Depends on the moon. March 9 or 10.
2027-03-10|NeatBookings|Eid al-Fitr|2027-03-01|FC IN|useful|Henna artists are busiest the night before Eid, and the date can move by a day.|The night before Eid, everyone wants henna: open both evenings.|Depends on the moon. March 9 or 10.
2027-03-10|JJ Pumps|Eid al-Fitr|2027-03-10|IN GJ|greeting|Customers and dealers in Gujarat celebrate it.|A plain, good-looking Eid Mubarak.|Depends on the moon. Check the day before posting.
2027-03-23|JJ Pumps|Dhuleti (Holi)|2027-03-23|IN GJ|greeting|The colour day, a public holiday in Gujarat.|A warm wish with bright powder colours.|
2027-03-26|Staffkin|Good Friday|2027-03-15|NS UK CA|useful|Good Friday is a paid day in many places. Easter Monday often is not.|Good Friday and Easter Monday are not the same kind of day off.|
2027-03-26|Keegix|Easter weekend|2027-03-17|NS UK CA|useful|Guests arrive Thursday night and many shops are shut on Friday.|Guests land Thursday night. The shops are shut Friday.|In Nova Scotia, Good Friday is a retail closing day.
2027-03-26|NeatBookings|Easter weekend|2027-03-17|UK CA|useful|Four days off need a note, not four days of messages.|Four days off, one note: what guests see when you're away.|
2027-04-01|Staffkin|Minimum wage changes|2027-03-22|WG PE NS|useful|Pay rates move on April 1 in several places.|Minimum wage moves on April 1 in some places: check three things before that pay run.|Only rates already published are shown. Others: check your province.
2027-04-15|JJ Pumps|Ram Navami|2027-04-15|IN GJ|greeting|A public holiday in Gujarat.|A quiet, respectful wish with marigolds.|
2027-04-19|JJ Pumps|Mahavir Janma Kalyanak|2027-04-19|IN GJ|greeting|A public holiday in Gujarat, with a large Jain community in Ahmedabad.|A quiet, respectful wish.|
2027-04-28|Staffkin|National Day of Mourning|2027-04-28|MO|remembrance|A day for workers who were killed or hurt at work.|One plain line. No product, no link.|No selling, no jokes.
2027-05-01|JJ Pumps|Gujarat Day|2027-05-01|GD|greeting|The day the state was formed.|A proud, simple wish for Gujarat.|
2027-05-09|Waypoint|Mother's Day|2027-04-28|MD|useful|Flower shops and bakers get a month of orders in a week.|"Can I still order for Sunday?" Say the last day once, everywhere.|Canada and the US. The UK's was March 7.
2027-05-09|NeatBookings|Mother's Day|2027-04-27|MD|useful|Salons get a rush the week before.|The week before Mother's Day: say how many you can take, then stop.|
2027-05-17|JJ Pumps|Eid al-Adha|2027-05-17|IN GJ|greeting|A public holiday in Gujarat.|A plain, good-looking wish.|Depends on the moon. Check the day before posting.
2027-05-24|Keegix|Victoria Day weekend|2027-05-12|SCH CA|useful|The first barbecue weekend, and nobody knows if the tank is full.|Is there gas in the barbecue? Pour warm water on the tank and feel for the cold line.|
2027-05-24|Staffkin|Victoria Day|2027-05-12|NS CA|useful|It is a paid holiday in Ontario and a normal Monday under Nova Scotia's rules.|A holiday in one province, a normal Monday in the next.|
2027-07-01|Keegix|Canada Day and July 4 weekends|2027-06-21|CA US|useful|Fireworks scare many dogs, and many guests bring one.|Somebody under the table hates fireworks: a quiet-room note for guests with dogs.|July 4 is a Sunday, so the US day off is Monday, July 5.
2027-07-01|Staffkin|Canada Day|2027-06-21|CA NS|useful|It lands on a Thursday, so everyone wants the Friday.|Canada Day is a Thursday. Who gets the Friday?|
2027-07-01|Waypoint|Canada Day|2027-06-18|CA|useful|A bill sent on a long weekend sits at the bottom of the pile.|Send the bill before the barbecue: a five-minute Tuesday.|
2027-07-01|NeatBookings|Canada Day and summer days off|2027-06-22|CA|useful|Small businesses close early the day before.|Closing at noon on Wednesday? Different hours for one day.|
2027-07-05|JJ Pumps|Rath Yatra (Ashadhi Bij)|2027-07-05|IN GJ|greeting|Ahmedabad's own big procession day.|A warm wish to Ahmedabad.|
2027-07-25|Waypoint|Quebec construction holiday|2027-07-14|QC|useful|Most building sites in Quebec stop for two weeks.|The crew is off for two weeks: which three messages can answer themselves?|July 25 to August 7.
2027-08-02|Keegix|August long weekend|2027-07-22|CA|useful|Lake weekend, wet towels everywhere.|Beach towels are not bath towels: say which pile is which.|Name and paid status differ by province.
2027-08-15|JJ Pumps|Independence Day, India|2027-08-15|IN|greeting|National day.|A simple, proud wish.|
2027-08-25|JJ Pumps|Janmashtami|2027-08-25|IN GJ|greeting|A public holiday in Gujarat.|A warm wish with a clay butter pot and peacock feather, no figure of a god.|
2027-09-04|JJ Pumps|Ganesh Chaturthi and Samvatsari|2027-09-04|IN GJ|greeting|Two festivals on one day in Gujarat.|A quiet wish that names both.|
2027-09-06|Keegix|Labour Day weekend|2027-08-26|NS US|useful|The last warm weekend, and a fridge full of half bottles.|What may the next guest keep? One line about leftovers.|
2027-09-06|Staffkin|Labour Day|2027-08-25|NS US|useful|Students go back to school and the schedule falls apart.|Ask your students for their class times before you write September.|
2027-09-06|NeatBookings|Labour Day|2027-08-26|NS US|useful|Everyone wants a back-to-school haircut in the same ten days.|The back-to-school rush: extra times on one Saturday.|
2027-09-30|Staffkin|National Day for Truth and Reconciliation|2027-09-30|CR CA|remembrance|A day of remembrance. Not every province makes it a paid day.|One plain, respectful line. No product, no link.|No selling, no jokes.
2027-10-11|Staffkin|Yom Kippur and Thanksgiving|2027-09-29|HE CA|useful|Both fall on the same Monday in 2027. Rosh Hashanah starts the evening of October 1.|Two holidays, one Monday: who needs a different day off?|
2027-10-11|Keegix|Thanksgiving, Canada|2027-09-30|CA|useful|Someone will buy a turkey that does not fit.|Measure the oven and the biggest pan before a guest buys the bird.|
2027-10-18|Waypoint|Small Business Week|2027-10-06|SB|useful|The one week people offer to help small businesses.|Pick one job to stop doing by hand this week.|October 18 to 24.
2027-10-18|NeatBookings|Karwa Chauth|2027-10-06|IN|useful|Henna artists are booked solid the day before.|The day before Karwa Chauth, hands are full: let people pick a time.|Mostly North India and families from there.
2027-10-29|Keegix|Diwali|2027-10-18|IN|useful|Families travel, and some will want to light diyas.|Guests may light diyas: say where a flame is fine.|
2027-10-29|Staffkin|Diwali|2027-10-15|IN|useful|A Friday this year, so ask early.|Diwali is a Friday this year. Ask before the schedule goes up.|
2027-10-29|JJ Pumps|Diwali|2027-10-29|IN GJ|greeting|The biggest greeting of the year.|A warm wish with real diyas.|
2027-10-30|JJ Pumps|Gujarati New Year (Bestu Varas)|2027-10-30|GJ|greeting|The first day of the new Gujarati year.|Nutan Varsh Abhinandan.|
2027-11-11|Staffkin|Remembrance Day|2027-11-11|VA NS|remembrance|A day of remembrance.|One plain, respectful line, or nothing.|No selling, no jokes.
2027-11-25|Keegix|Thanksgiving, US|2027-11-15|US|useful|Eight people, six chairs.|Count the chairs before they do.|
2027-11-25|NeatBookings|Thanksgiving, US|2027-11-12|US|useful|A four-day break with no one at the desk.|Four days off, and the page says so.|
2027-12-23|JJ Pumps|Farmers' Day (Kisan Diwas)|2027-12-23|KD|greeting|India's day for farmers, the people these pumps are made for.|A thank-you to farmers.|
2027-12-25|Keegix|Hanukkah and Christmas|2027-12-13|HE UK|useful|Hanukkah starts the evening of December 24, so both land together.|Is there a tree? Is there a menorah? Say so before they pack.|
2027-12-25|Staffkin|Christmas on a Saturday|2027-12-13|UK NS|useful|The day off may move to Monday, depending on where you are.|Christmas is a Saturday. Which day is the day off?|UK: Monday, December 27 and Tuesday, December 28.
2027-12-25|Waypoint|Year-end break|2027-12-14|UK|useful|Quotes go quiet for two weeks.|One list to finish before you turn the phone over.|
2027-12-25|NeatBookings|Year-end break|2027-12-15|UK|useful|The week nobody knows what is open.|Put the last day and the first day in one note.|
'''.strip().split('\n')]
SKIP='''
Uttarayan, January 14 (JJ Pumps)|A greeting is already made.
Republic Day, January 26 (JJ Pumps)|A greeting is already made.
Martin Luther King Jr. Day, January 18|A day about a person's life. No brand here has something true to add.
Australia Day, January 26|A day many people mourn. No greeting.
Valentine's Day, February 14|Staffkin and Waypoint already have posts that day or that week.
T4 slips, end of February|February 28 is a Sunday, and I could not open the Canada Revenue Agency page that says what happens then.
Maha Shivratri, March 6 (JJ Pumps)|A night of fasting and prayer. Two other JJ greetings already fall in March.
UK Mother's Day, March 7|Too close to the Canada and US one, which has two posts.
Clocks change, March 14|Keegix already has a post that day in the March plan.
St. Patrick's Day, March 17|Nothing true to say beyond a joke.
Ugadi, Gudi Padwa and Cheti Chand, April 7|Two JJ greetings already fall in April.
Passover, evening of April 21|No brand had a tip good enough to respect the day.
UK digital tax rules, April 6|Tax advice for another country. Better left to an accountant there.
Anzac Day, April 25|A day of remembrance outside the brands' home. No post.
Canadian tax day, April 30|Waypoint already has a post on April 6. The 2027 dates were not on the CRA page yet.
Akha Teej, May 9 (JJ Pumps)|Not on the government lists, and I could not confirm the farming custom for Gujarat.
UK bank holidays, May 3 and May 31|Covered by the May weekend posts.
Muharram and Ashura, June 16|A day of mourning for many. No greeting.
Juneteenth, June 18 (observed)|Not our story to use for marketing.
National Indigenous Peoples Day, June 21|Kept for one plain line on September 30 instead.
Father's Day, June 20|Too close to the Mother's Day idea.
Raksha Bandhan, August 17 (JJ Pumps)|Two JJ greetings already fall in August.
Navratri and Dussehra, October 9 (JJ Pumps)|Two JJ greetings already fall in October. The government list also gives no first night for Navratri.
Black Friday, November 26|No brand has a sale, and we never invent one.
'''.strip().split('\n')
BR=['Keegix','Staffkin','Waypoint','NeatBookings','JJ Pumps']
d=lambda s:D.date.fromisoformat(s)
f=lambda s:f"{d(s):%a} {d(s):%b} {d(s).day}"
if __name__=='__main__':
    R.sort(key=lambda r:(r[0],r[3],BR.index(r[1])))
    bad=0
    n=collections.Counter()
    for r in R:
        assert len(r)==9,r
        lead=(d(r[0])-d(r[3])).days
        ok= lead==0 if r[5]!='useful' else 7<=lead<=14
        if not ok: print('LEAD',lead,r[:4]); bad=1
        n[(r[1],r[0][:7])]+=1
        for k in r[4].split(): S[k]
    for k,v in n.items():
        if v>2: print('MORE THAN 2',k,v)
    seen=collections.Counter((r[1],r[3]) for r in R)
    print([k for k,v in seen.items() if v>1],len(R),collections.Counter(r[1] for r in R))
    src=lambda r:', '.join(f'[{S[k][0]}]({S[k][1]})' for k in r[4].split())
    o=['# Important dates for 2027','','Drafts only. Nothing here is posted or scheduled.','','Every date was checked at the linked source on December 26, 2026. Festivals that follow the moon can move by a day, so check again the week before. Greetings go out on the day. Useful posts go out 7 to 14 days before.','','Pictures and captions are made for January to June. July to December is the list and one-line ideas.','']
    m=''
    for r in R:
        mm=f"{d(r[0]):%B}"
        if mm!=m: o+=['',f'## {mm}','','| Date | Brand | What it is | Post on | Post idea | Why this brand | Good to know | Source |','|---|---|---|---|---|---|---|---|']; m=mm
        o.append(f"| {f(r[0])} | {r[1]} | {r[2]} | {f(r[3])} | {r[7]} | {r[6]} | {r[8] or ' '} | {src(r)} |")
    o+=['','## Dates left out, and why','','| Date | Why |','|---|---|']+[f"| {a} | {b} |" for a,b in (s.split('|') for s in SKIP)]
    open('../CALENDAR-2027.md','w').write('\n'.join(o)+'\n')
    w=csv.writer(open('../calendar-2027.csv','w',newline=''))
    w.writerow(['date','weekday','brand','event','post_on','post_weekday','kind','idea','why','note','source_1','source_2','source_3'])
    for r in R:
        u=[S[k][1] for k in r[4].split()]+['','','']
        w.writerow([r[0],f"{d(r[0]):%A}",r[1],r[2],r[3],f"{d(r[3]):%A}",r[5],r[7],r[6],r[8]]+u[:3])

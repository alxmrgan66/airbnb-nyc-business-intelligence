import csv,json,collections,pathlib
p=pathlib.Path(__file__).resolve().parents[1]
r=list(csv.DictReader(open(p/'data/AB_NYC_2019.csv',encoding='utf-8-sig')))
g=collections.defaultdict(list)
for x in r:g[x['neighbourhood_group'],x['neighbourhood']].append(float(x['price']))
a=[]
for x in r:
 if not all(x[k] for k in ['price','minimum_nights','availability_365']):continue
 price=float(x['price']); n=int(x['minimum_nights']); group=x['neighbourhood_group']; hood=x['neighbourhood']; v=g[group,hood]
 a.append([group,hood,x['room_type'],float(x['latitude']),float(x['longitude']),price,n,float(x['reviews_per_month']) if x['reviews_per_month'] else None,int(x['calculated_host_listings_count']),price-sum(v)/len(v),price*n,int(x['availability_365'])/365,price/n])
(p/'data/listings.json').write_text(json.dumps(a,separators=(',',':')))
print(len(a))

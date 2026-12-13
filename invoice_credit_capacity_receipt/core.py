
from collections import Counter

def run(data):
    accounts=data["balances"]
    credits=data["credits"]
    if not isinstance(accounts,list) or not isinstance(credits,list) or max(len(accounts),len(credits))>10000:
        raise ValueError("rows")
    balances={}
    def item(row, field):
        key=row["invoice"],row["currency"]
        if any(not isinstance(x,str) or not x for x in key):
            raise ValueError("identity")
        value=row[field]
        if type(value) is not int or not 0<=value<=10**12:
            raise ValueError("amount")
        return key,value
    for row in accounts:
        key,value=item(row,"balance")
        if key in balances:
            raise ValueError("duplicate balance")
        balances[key]=value
    posted=Counter()
    ids=set()
    for row in credits:
        key,value=item(row,"amount")
        credit=row["credit"]
        if not isinstance(credit,str) or not credit or credit in ids:
            raise ValueError("credit ID")
        ids.add(credit)
        posted[key]+=value
    return {"rows":[dict(invoice=i,currency=c,credits=total,balance=balances.get((i,c)),
                         excess=max(0,total-balances[i,c]) if (i,c) in balances else None)
                    for (i,c),total in sorted(posted.items())]}

# Created and owned by Shoukhin.
"""Evaluate static strict-majority quorum under modeled failures."""
import argparse
import json

def name(value,label):
    if not isinstance(value,str) or not value.strip():
        raise ValueError("invalid "+label)
    return value

def names(value,label):
    if not isinstance(value,list):
        raise ValueError("invalid "+label)
    result=[name(x,label) for x in value]
    if len(set(result))!=len(result):
        raise ValueError("duplicate "+label)
    return set(result)

def analyze(voters,scenarios):
    if not isinstance(voters,list) or not voters or not isinstance(scenarios,list):
        raise ValueError("nonempty voter list and scenario list required")
    members={}
    domains=set()
    for voter in voters:
        if not isinstance(voter,dict):
            raise ValueError("invalid voter")
        ident=name(voter.get("id"),"voter ID")
        domain=name(voter.get("domain"),"failure domain")
        weight=voter.get("weight")
        if ident in members or type(weight) is not int or not 1<=weight<=10**9:
            raise ValueError("duplicate voter or invalid weight")
        members[ident]=(weight,domain)
        domains.add(domain)
    total=sum(w for w,_ in members.values())
    required=total//2+1
    results=[]
    scenario_ids=set()
    for scenario in scenarios:
        if not isinstance(scenario,dict):
            raise ValueError("invalid scenario")
        ident=name(scenario.get("id"),"scenario ID")
        if ident in scenario_ids:
            raise ValueError("duplicate scenario ID")
        scenario_ids.add(ident)
        failed=names(scenario.get("failed_members",[]),"member")
        failed_domains=names(scenario.get("failed_domains",[]),"domain")
        if not failed<=members.keys() or not failed_domains<=domains:
            raise ValueError("unknown voter or domain")
        unavailable={m for m,(_,d) in members.items() if m in failed or d in failed_domains}
        available=total-sum(members[m][0] for m in unavailable)
        results.append({"id":ident,"unavailable_members":sorted(unavailable),"available_weight":available,
                        "has_quorum":available>=required,"margin":available-required})
    return {"total_weight":total,"required_weight":required,"scenarios":results}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("object required")
        print(json.dumps(analyze(x.get("voters"),x.get("scenarios")),indent=2))
    except (OSError,ValueError):
        p.error("invalid quorum scenario")
if __name__=="__main__":
    main()

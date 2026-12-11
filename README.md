# quorum-availability-planner

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Estimate whether a cluster retains a weighted majority after member or failure-domain outages.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Weighted voters, domains and hypothetical failure scenarios |
| Output | Available voting weight and quorum results |
| Limits | Static numerical model, not consensus, fencing or production takeover. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py voters.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#DistributedSystems #HighAvailability #Python #Quorum #Resilience #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Analyze whether weighted voting members can retain strict-majority quorum after modeled failures.

## Usage (Python 3.10+)

```sh
python tool.py voters.json
python -m unittest -v
```

Example JSON input:

```json
{
  "voters": [
    {
      "id": "node-a",
      "weight": 1,
      "domain": "zone-a"
    },
    {
      "id": "node-b",
      "weight": 1,
      "domain": "zone-b"
    },
    {
      "id": "witness",
      "weight": 1,
      "domain": "zone-c"
    }
  ],
  "scenarios": [
    {
      "id": "single-loss",
      "failed_members": [
        "node-a"
      ]
    },
    {
      "id": "zone-loss",
      "failed_domains": [
        "zone-b"
      ]
    }
  ]
}
```

A static weighted-majority model. It sums available voting weights against floor(total weight/2)+1. Failed domains remove all members assigned to them; failed-member and failed-domain sets are combined without double counting. A voter can belong to one failure domain in this simplified model. No consensus implementation, leader election, quorum reconfiguration, connectivity test, fencing or production takeover is provided. A numerical quorum alone does not establish safe distributed execution. Use synthetic topology and names only in public demonstrations.

## License
MIT. See LICENSE.

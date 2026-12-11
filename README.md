# quorum-availability-planner

Created and owned by Shoukhin.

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

# Past free: what to do as a limit fills

Run `python3 S/db_headroom.py headroom limits.json` first. Act on the highest share used.

| Share used | Do this | Owner |
|---|---|---|
| 70 percent | Optimise: add the missing index, pool or close idle connections, archive rows older than the retention rule, move logs and analytics out of the main database | the team, with the Database Engineer Agent |
| 90 percent | Split the workload (move files to object storage, logs to a log store, search to its own service) or write the upgrade memo now | the team, memo to the owner |
| 100 percent | The provider throttles, pauses or refuses writes. Restore service first (archive, delete test data, raise the limit if the owner approves), then decide | the owner |

## Upgrade options: cost at 2x and 10x

For each paid option the user can see on the provider page today:

1. Write its billing model (awake time, storage, operations, transfer, users or projects).
2. Take today's use per limit from `limits.json`.
3. Cost at 2x = the plan's price for twice today's use on its billed measure, including any overage rate.
4. Cost at 10x = the same at ten times today's use.
5. Write the date the prices were read. Never use prices from memory.

| Option | Billing model | Base price | Cost at 2x | Cost at 10x | Read on |
|---|---|---|---|---|---|

## Upgrade memo

- The limit, today's share and the date it will be hit at the current growth rate.
- What optimising and splitting would buy (in weeks or percent).
- Two or three options from the table, with one pick.
- The decision goes to the owner. Nothing is upgraded or carded without their yes.

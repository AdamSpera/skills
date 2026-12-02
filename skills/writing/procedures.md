# Procedures

Use this for MOPs, runbooks, SOPs, and other steps that change a system.

## Every procedure

- In the first lines, say what the procedure changes and on which systems.
- Prechecks: record the state before you change anything. Save the output.
- Steps: number them. Put one action and its exact command in each step.
- After each step that changes state, say what the output must show.
- Stop points: say where to stop, check, and decide to continue or roll back.
- Rollback: give commands and checks, the same as for the main steps. "Restore from backup" is not enough.
- Post-checks: do the prechecks again, and compare the output.
- For a wait, repeat a check at an interval, and give a time limit.
- Keep passwords and addresses out of the procedure. Say where to get them.

## Choose a style

| Style | Use for |
|---|---|
| Runbook | A task that a person or a team repeats, such as a lab task or a routine change |
| MOP | A production change that goes through a change window or an approval board |
| Agent | A procedure that an agent runs itself |

The examples show the format. Use the systems and commands of the user.

### Runbook

````markdown
# Upgrade a vPC pair to NX-OS 10.4(3)

Upgrade one peer at a time. Start the second peer only when the first is back and vPC is up.

## Prechecks

Run these on both peers, and save the output.

1. `copy scp://<server>/nxos64-cs.10.4.3.F.bin bootflash: vrf management`
2. `dir bootflash: | include 10.4.3` must show the image.
3. `show install all impact nxos bootflash:nxos64-cs.10.4.3.F.bin` must show no incompatible modules.
4. `show vpc`, `show interface status`, and `show ip route summary`. Save the output.

## Steps

Do these on one peer, then on the other.

1. `copy running-config startup-config` must show `Copy complete`.
2. `install all nxos bootflash:nxos64-cs.10.4.3.F.bin`
3. Run `show version` every 60 s until it shows 10.4(3). If it does not after 20 min, stop and roll back.
4. Run `show vpc` every 60 s until the peer link and all vPCs are up. If they are not up after 10 min, stop and roll back.

## Rollback

1. `install all nxos bootflash:<previous image>`
2. Run `show version` every 60 s until it shows the previous release. If it does not after 20 min, call the TAC.
3. `show vpc` must match the saved output.

## Post-checks

1. Run `show vpc`, `show interface status`, and `show ip route summary` on both peers.
2. Compare each output with the saved output. The route counts and the interface states must match.
````

### MOP

````markdown
# MOP: NX-OS 10.4(3) upgrade, DC1 leaf pair 101/102

| | |
|---|---|
| Change | CHG0012345 |
| Window | Sat 02:00 to 04:00 ET |
| Devices | leaf-101, leaf-102 (vPC domain 10) |
| Impact | No outage expected. Each peer reloads in turn. |
| Owner | <name> |
| Go/no-go | After leaf-101 is back on 10.4(3) |

## Prechecks

| Check | Command | Expected |
|---|---|---|
| Image | `dir bootflash: \| include 10.4.3` | Image on both peers |
| Impact | `show install all impact nxos bootflash:nxos64-cs.10.4.3.F.bin` | No incompatible modules |
| vPC | `show vpc` | Peer link and all vPCs up |
| Routes | `show ip route summary` | Save the count |

Save the output of each check.

## Steps

| # | Device | Action | Expected |
|---|---|---|---|
| 1 | leaf-101 | `copy running-config startup-config` | `Copy complete` |
| 2 | leaf-101 | `install all nxos bootflash:nxos64-cs.10.4.3.F.bin` | Switch reloads |
| 3 | leaf-101 | `show version` every 60 s, for up to 20 min | 10.4(3) |
| 4 | leaf-101 | `show vpc` every 60 s, for up to 10 min | Matches the precheck |
| | | **Go/no-go.** If step 3 or 4 fails, roll back leaf-101 and stop. | |
| 5 | leaf-102 | Repeat steps 1 to 4 | Same |

## Rollback

| # | Action | Expected |
|---|---|---|
| 1 | `install all nxos bootflash:<previous image>` on the affected peer | Switch reloads |
| 2 | `show version` every 60 s, for up to 20 min | Previous release |
| 3 | `show vpc` | Matches the precheck |

## Post-checks

Repeat each precheck on both peers. Compare the output with the saved output.
````

### Agent

````markdown
# nxos-upgrade-vpc

For an AI agent or a person. Follow the steps in order. Device addresses and credentials are not here. Ask the user for them.

1. On both peers, run `show install all impact nxos bootflash:<image>`, `show vpc`, and `show ip route summary`. Save the output. If the impact check shows an incompatible module, stop and report.
2. On peer A, run `copy running-config startup-config`, then `install all nxos bootflash:<image>`.
3. Run `show version` every 60 s until it shows the target release. If this takes more than 20 min, stop and report.
4. Run `show vpc` every 60 s until the peer link and all vPCs are up. If they are not up after 10 min, run `install all nxos bootflash:<previous image>` on peer A, and report.
5. Do steps 2 to 4 on peer B.
6. Run the checks from step 1 again, and compare them with the saved output.
7. Finish with a table: the release, the vPC state, and the route count of each peer, before and after.
````

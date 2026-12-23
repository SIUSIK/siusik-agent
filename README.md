# SiuSik Agent

**Why should an AI character’s life revolve around the player?**

In the game [*In her company*](https://jackliu-dev.pages.dev/projects/in-her-company/?lang=en), **you play Black, a silent cat** on the bank of Hong Kong’s Tuen Mun River. SiuSik has a life of her own. Either of you can approach the other or walk away, but she has more power than you do to change the world you share.

My final-year research in Cultural Studies at CUHK explores *techno-intimacy* through this game. Given that difference in power, when, if ever, does sharing a place with SiuSik feel like being close to her?

## What does staying still mean?

SiuSik reaches down. You stay still. Maybe you want her to pick you up. Maybe you’re watching the river.

I want SiuSik to be free to make the first move. I also want you to be able to sit there without the game deciding what you meant. You can see that choice in the last two lines of the Python demo.

```text
Black's motion     still
Cause of motion    unknown
```

In the [Unreal Engine prototype](PROGRESS.md), I separate what SiuSik intends to do, what the game allows her to do, and what we can observe afterwards. You can [run three examples](#run-the-examples) of how that distinction works.

## Three questions you can test

### 1. Who decides whether SiuSik picks you up?

Holding `F` cannot make SiuSik reach for you. Once she reaches, the lift begins only if you hold `F` and the simulation reports physical support. Either of you can end it.

| Step in [the example](demo.py) | Result |
| --- | --- |
| Black holds `F` alone | Idle |
| SiuSik reaches | Reaching |
| Black has support with `F` released | Reaching |
| Black has support with `F` held | Carrying |
| Black releases `F` | Lowering begins in that frame |
| Black is still above the ground | Lowering continues |
| Black reaches the ground | Idle |

Try changing the fourth frame in [demo.py](demo.py) to `Frame(support=True)`. The carrying phase will never begin. In a game, the physics engine would supply the support and ground checks.

### 2. What if SiuSik stops halfway?

Each request to walk gets a new ID. Once a walk stops, replaying its request has no effect. SiuSik can still start a new walk. The `RouteTests` in [test_agency.py](test_agency.py) also check that a late cancellation cannot interrupt a newer walk.

### 3. Do smaller waves mean the water level fell?

In the river example, wave amplitude falls from 2 cm to 1 cm while the water level stays at 4 cm. Without a second reading, [the code](agency.py) leaves the change unresolved. The same principle applies to Black. We can see that Black stayed still. To learn what that meant to the player, we’d have to ask.

## Run the examples

Run these commands with Python 3.9 or newer from the directory containing this README.

```sh
python3 -B demo.py
python3 -B -m unittest -v
```

This standalone Python sample runs offline using just the standard library. It uses synthetic inputs and includes no Unreal project, live model, player records or research transcripts. The 13 tests check how the rules behave under those inputs. How often SiuSik initiates contact in the game and how players experience it remain open questions.

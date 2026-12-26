# SiuSik Agent

**English** · [繁體中文](README.zh-Hant.md)　|　[Run the examples](#run-the-examples) · [Development notes](PROGRESS.md)

**Why should an AI character’s life revolve around the player?**

In the game [*In her company*](https://jackliu-dev.pages.dev/projects/in-her-company/?lang=en), **you play Black, a silent cat** on the bank of Hong Kong’s Tuen Mun River. SiuSik has a life of her own. Either of you can approach the other or walk away, but she has more power than you do to change the world you share.

Neither of you speaks. When she stops beside you, what makes it feel as though she stopped *for you*?

I’m Jack Liu. I’m exploring *techno-intimacy* in my final-year Cultural Studies project at The Chinese University of Hong Kong. Given that difference in power, when, if ever, does sharing a place with SiuSik feel like being close to her?

I designed the characters, the world and the rules of interaction. I use AI tools to generate code for the Unreal Engine prototype and Python tests.

This repository contains **three small, runnable examples**. They use made-up events so you can change one condition at a time. [What has been tested?](PROGRESS.md)

## What does staying still mean?

SiuSik reaches down. You stay still. Maybe you want her to pick you up. Maybe you’re watching the river.

I want SiuSik to be free to make the first move. I also want you to be able to sit there without the game deciding what you meant. You can see that choice in the last two lines of the Python demo.

```text
Black's motion     still
Cause of motion    unknown
```

The prototype keeps three questions separate. What did SiuSik intend? What happened in the world? What did the encounter mean to the player? Only the player can answer the last one.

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

Now keep `F` held and leave the physical support unchanged. In [demo.py](demo.py), two copies of the same moment differ only in whether SiuSik chooses to put Black down.

```text
SiuSik continues         carrying
SiuSik withdraws         lowering
```

Try changing the fourth frame of the seven-step sequence to `Frame(support=True)`. That sequence never reaches `carrying`. The two comparisons above start separately from `carrying`, so you can still see what happens when she lets go.

### 2. What if SiuSik stops halfway?

Each request to walk gets a new ID. Once a walk stops, replaying its request has no effect. SiuSik can still start a new walk. The `RouteTests` in [test_agency.py](test_agency.py) also check that a late cancellation cannot interrupt a newer walk.

### 3. Do smaller waves mean the water level fell?

In the river example, wave amplitude falls from 2 cm to 1 cm while the water level stays at 4 cm. Remove the second reading and [the code](agency.py) leaves the change unknown. A missing reading cannot tell us that the water stayed the same. The same principle applies to Black. We can see that Black stayed still. To learn what that meant to the player, we’d have to ask.

## Run the examples

Run these commands with Python 3.9 or newer from the directory containing this README.

```sh
python3 -B demo.py
python3 -B -m unittest -v
```

The sample runs offline with the Python standard library. The [14 tests](test_agency.py) check how the rules behave with synthetic inputs. They cannot tell us how often SiuSik initiates contact in the game or how players experience it.

## What is public?

This repository contains the standalone sample, tests and development notes. The game, its character writing, artwork, live controller, recordings and research materials remain separate. No licence to reuse the game, its characters or its assets is offered here.

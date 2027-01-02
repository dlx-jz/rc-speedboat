# Contributing to RC speedboat

Pull requests, test reports and corrections are all welcome. You don't need to write code: one measurement or one photo of a printed part is useful.

## Most useful right now

- Print and assembly reports, even for one part
- Float tests, above all the water level at the stern
- Outboards that fit the transom plate, with weight and hole pattern
- Hull shape ideas from people who run fast boats

## Send a change

1. Pick an [open issue](https://github.com/dlx-jz/rc-speedboat/issues), or open one for bigger ideas so we can agree on the approach.
2. Fork the repo and make a branch.
3. Change the scripts in `cad/`, then rebuild:

```
cd cad
pip install -r requirements.txt
python build.py
python check.py hit
```

4. Open a pull request. Say what you changed and how you checked it.

Small, single-purpose pull requests are easiest to accept.

## Ground rules

- Sizes are in millimetres.
- Say clearly what is measured, estimated or untested.
- Don't add files whose licence doesn't allow it, such as makers' own CAD models.
- Contributions are shared under this repo's MIT licence.

Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).

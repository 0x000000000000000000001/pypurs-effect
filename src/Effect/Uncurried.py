# pypurs: raw
def _mk_eff_fn(n):
    def _mk(fn):
        def _wrapped(*args):
            cur = fn
            for i in range(n):
                cur = cur(args[i])
            return cur()

        return _wrapped

    return _mk


def _run_eff_fn(n):
    def _run(fn):
        def _collect(acc):
            if len(acc) == n:

                def _eff():
                    return fn(*acc)

                return _eff
            return lambda x: _collect([*acc, x])

        return _collect([])

    return _run


mkEffectFn1 = _mk_eff_fn(1)
mkEffectFn2 = _mk_eff_fn(2)
mkEffectFn3 = _mk_eff_fn(3)
mkEffectFn4 = _mk_eff_fn(4)
mkEffectFn5 = _mk_eff_fn(5)
mkEffectFn6 = _mk_eff_fn(6)
mkEffectFn7 = _mk_eff_fn(7)
mkEffectFn8 = _mk_eff_fn(8)
mkEffectFn9 = _mk_eff_fn(9)
mkEffectFn10 = _mk_eff_fn(10)

runEffectFn1 = _run_eff_fn(1)
runEffectFn2 = _run_eff_fn(2)
runEffectFn3 = _run_eff_fn(3)
runEffectFn4 = _run_eff_fn(4)
runEffectFn5 = _run_eff_fn(5)
runEffectFn6 = _run_eff_fn(6)
runEffectFn7 = _run_eff_fn(7)
runEffectFn8 = _run_eff_fn(8)
runEffectFn9 = _run_eff_fn(9)
runEffectFn10 = _run_eff_fn(10)

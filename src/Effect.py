# pypurs: raw
def pureE(a):
    def _eff():
        return a

    return _eff


def bindE(a):
    def _g(f):
        def _eff():
            return f(a())()

        return _eff

    return _g


def untilE(f):
    def _eff():
        while not f():
            pass

    return _eff


def whileE(f):
    def _g(a):
        def _eff():
            while f():
                a()

        return _eff

    return _g


def forE(lo):
    def _g1(hi):
        def _g2(f):
            def _eff():
                for i in range(lo, hi):
                    f(i)()

            return _eff

        return _g2

    return _g1


def foreachE(xs):
    def _g(f):
        def _eff():
            for x in xs:
                f(x)()

        return _eff

    return _g

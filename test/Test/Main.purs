module Test.Main where

import Prelude

import Effect (Effect, forE, foreachE, untilE, whileE)
import Effect.Ref as Ref
import Effect.Uncurried (mkEffectFn2, runEffectFn2)
import Effect.Unsafe (unsafePerformEffect)
import Test.Assert (assertEqual)

main :: Effect Unit
main = do
  ref <- Ref.new 0
  forE 1 6 \i -> Ref.modify_ (_ + i) ref
  sum1 <- Ref.read ref
  assertEqual { actual: sum1, expected: 15 }

  Ref.write 0 ref
  foreachE [ 10, 20, 30 ] \x -> Ref.modify_ (_ + x) ref
  sum2 <- Ref.read ref
  assertEqual { actual: sum2, expected: 60 }

  Ref.write 0 ref
  whileE ((_ < 5) <$> Ref.read ref) (Ref.modify_ (_ + 1) ref)
  c1 <- Ref.read ref
  assertEqual { actual: c1, expected: 5 }

  Ref.write 0 ref
  untilE do
    n <- Ref.modify (_ + 1) ref
    pure (n >= 4)
  c2 <- Ref.read ref
  assertEqual { actual: c2, expected: 4 }

  let addEff = mkEffectFn2 \a b -> pure (a + b)
  r <- runEffectFn2 addEff 19 23
  assertEqual { actual: r, expected: 42 }

  assertEqual { actual: unsafePerformEffect (pure 99), expected: 99 }

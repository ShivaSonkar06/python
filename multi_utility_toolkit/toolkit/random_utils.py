"""Random data generation built on the standard `random` module."""

import random
import string

# SystemRandom uses the operating system's secure source - suitable for passwords/OTPs.
_secure = random.SystemRandom()


def random_number(low, high):
    if low > high:
        low, high = high, low
    return random.randint(low, high)


def random_list(size, low, high):
    if size <= 0:
        raise ValueError("List size must be greater than zero.")
    return [random_number(low, high) for _ in range(size)]


def random_sample(dataset, count):
    """Simulate random sampling (without replacement) from a dataset."""
    count = min(count, len(dataset))
    return random.sample(list(dataset), count)


def random_password(length=8):
    """Password containing at least one lowercase, uppercase, digit and symbol."""
    if length < 4:
        raise ValueError("Password length must be at least 4.")
    pools = [string.ascii_lowercase, string.ascii_uppercase, string.digits, "@#$%&*!"]
    chars = [_secure.choice(pool) for pool in pools]
    everything = "".join(pools)
    chars += [_secure.choice(everything) for _ in range(length - 4)]
    _secure.shuffle(chars)
    return "".join(chars)


def random_otp(length=6):
    if length < 4:
        raise ValueError("OTP length must be at least 4.")
    return "".join(_secure.choice(string.digits) for _ in range(length))


def dice_game(rounds=1):
    """Game simulation: two players roll a die each round, higher roll wins the round."""
    if rounds <= 0:
        raise ValueError("Number of rounds must be greater than zero.")
    results, score = [], [0, 0]
    for number in range(1, rounds + 1):
        p1, p2 = random.randint(1, 6), random.randint(1, 6)
        if p1 > p2:
            score[0] += 1
            outcome = "Player 1 wins"
        elif p2 > p1:
            score[1] += 1
            outcome = "Player 2 wins"
        else:
            outcome = "Draw"
        results.append("Round %d: Player 1 rolled %d, Player 2 rolled %d -> %s"
                       % (number, p1, p2, outcome))
    if score[0] > score[1]:
        final = "Player 1 wins the game!"
    elif score[1] > score[0]:
        final = "Player 2 wins the game!"
    else:
        final = "The game is a draw!"
    return results, score, final


if __name__ == "__main__":
    print("Number:", random_number(1, 100))
    print("List:", random_list(5, 1, 50))
    print("Password:", random_password(8))
    print("OTP:", random_otp())

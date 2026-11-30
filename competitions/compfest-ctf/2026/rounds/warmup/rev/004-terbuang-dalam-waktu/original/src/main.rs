use std::io::{self, Write};
const MAX: u128 = 10000u128;

fn is_prime_slow(n: u128) -> bool {
    if n < 2 {
        return false;
    }
    let mut count = 0;
    for i in 1..=n {
        if n % i == 0 {
            count += 1;
        }
    }
    count == 2
}

fn worst_two_factors(n: u128) -> Option<(u128, u128)> {
    for i in (1..=n.isqrt()).rev() {
        for j in 1..=n {
            if i * j == n {
                if is_prime_slow(i) && is_prime_slow(j) {
                    return Some((i, j)); 
                }
            }
        }
    }
    None
}
fn sieve(limit: u128) -> Vec<u128> {
    let max = limit.min(u128::from(usize::MAX as u128)) as usize;

    let mut is_prime = vec![true; max + 1];
    is_prime[0] = false;
    if max >= 1 {
        is_prime[1] = false;
    }

    for i in 2..=((max as f64).sqrt() as usize) {
        if is_prime[i] {
            let mut j = i * i;
            while j <= max {
                is_prime[j] = false;
                j += i;
            }
        }
    }

    is_prime
        .iter()
        .enumerate()
        .filter_map(|(i, &prime)| if prime { Some(i as u128) } else { None })
        .collect()
}

fn find(n: u128) -> u128 { 
    let primes = sieve(MAX);
    for i in 0..MAX {
        if primes[i as usize] == n {
            return i;
        }
    }
    0
}


fn print_char(a: u128, b: u128) -> (){
    let choose = std::cmp::min(a,b);
    let index = find(choose);
    print!("{}", char::from_u32(index as u32).unwrap());
    io::stdout().flush().unwrap();
}

fn main() {
    let numbers = vec![296897, 407773, 371989, 359083, 525617, 693463, 1151347, 1412263, 1133779, 1295773, 4937407, 3453221, 7665473, 14633461, 3529531, 33441427, 21137803, 59956159, 39781891, 73283339, 236945893, 232021619, 127614433, 100090693, 627190601, 1045599587, 2597548319, 3087812263, 625591457, 8570991313, 8046078413, 15604831129, 16103118527, 36371026511, 14667543731, 83776654601, 81739909583, 262680836707, 253809868583, 318603858827, 139739975477, 1214028986257, 2206550011879, 2386623592909, 3608982374923, 4637823757487, 6248018430631, 11874338113349, 28108710060329, 6468155788027, 79179344172337, 70154181334141, 88144673438963, 194259595482731, 48434529637297, 424080103236463, 741149254593809, 714178936810693, 2465348377688563, 1038059621534269, 2005818609296393, 7137634035162643, 16786512861976279, 20710409096021303, 31019701142364607];

    for &n in &numbers {
        match worst_two_factors(n) {
            Some((a, b)) => print_char(a,b),
            None => println!("???????"),
        }
    }
}
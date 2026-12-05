use std::collections::HashMap;
use std::fs;

fn main() {
    let input = fs::read_to_string("./input.txt").expect("Could not read input.txt");
    // Rust learning 101 - Whenever we call a function, if it can throw an error 
    // then we have to handle the erroneous condition as well.

    let mut diction: HashMap<i64, i64> = HashMap::new();
    for line in input.lines() {
        match line.trim().parse::<i64>() {
            Ok(0) | Err(_) => break,
            Ok(val) => *diction.entry(val).or_insert(0) += 1,
        }
    }

    // Part 1
    let mut items: Vec<[i64; 2]> = diction.iter().map(|(&k, &v)| [v, k]).collect();
    items.sort_by(|a, b| b.cmp(a));
    let selected = &items[..items.len().min(3)];
    println!("{:?}", selected);

    let result: i64 = selected.iter().map(|&[_, v]| v).product();
    println!("Result for part 1 = {}", result);

    // Part 2
    let mut items: Vec<[i64; 2]> = diction.iter().map(|(&k, &v)| [v, k]).collect();
    items.sort();
    let selected = &items[..items.len().min(3)];
    println!("{:?}", selected);

    let result: i64 = selected.iter().map(|&[_, v]| v).product();
    println!("Result for part 2 = {}", result);
}
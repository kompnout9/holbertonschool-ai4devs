function findMax(numbers) {
    let max = 0;

    for (let i = 0; i < numbers.length; i++) {
        if (numbers[i] > max) {
            max = numbers[i];
        }
    }

    return max;
}

const temps = [-12, -5, -20, -3];
console.log("Max temperature:", findMax(temps));
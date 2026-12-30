// Sort an array of numbers in ascending order and return the median
function getMedian(numbers) {
    if (numbers.length === 0) {
        return null;
    }

    const sorted = [...numbers].sort((a, b) => a - b);
    const mid = Math.floor(sorted.length / 2);

    if (sorted.length % 2 === 0) {
        return (sorted[mid - 1] + sorted[mid]) / 2;
    }
    return sorted[mid];
}

const values = [10, 2, 35, 4, 18];
console.log("Median:", getMedian(values));

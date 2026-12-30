// Sort an array of numbers in ascending order and return the median
function getMedian(numbers) {
    if (numbers.length === 0) {
        return null;
    }

    // Bug: Array.prototype.sort() sorts elements as strings by default (e.g. 10 comes before 2)
    const sorted = [...numbers].sort();
    const mid = Math.floor(sorted.length / 2);

    if (sorted.length % 2 === 0) {
        return (sorted[mid - 1] + sorted[mid]) / 2;
    }
    return sorted[mid];
}

const values = [10, 2, 35, 4, 18];
console.log("Median:", getMedian(values));

// Executed in the existing JavaScript tool; exact integer arithmetic only.
const numerator=58n*2400n-1n-800n;
const denominator=2400n;
// pi>3 implies 1/(800*pi)<1/2400, and higher terms <1/3.
// Actual results: numerator=138399; >57*2400 and >50*2400 are both true.
const result={numerator:String(numerator),denominator:String(denominator),greater_than_57:numerator>57n*denominator,greater_than_50:numerator>50n*denominator};

"""

TODO:
Multiple tests.
A patient tests positive twice on independent tests (both 99% accurate, disease prevalence 1 in 10,000).
What is P(sick) after both tests? Use the posterior from the first test as the prior for the second.

"""

prior = 1 / 10000   # The disease is rare; p(Sick)
likelihood = 0.99;  # The accuracy of test ; p(positive | sick);
false_positive_rate = 1 - likelihood # false positive; p(positive | not sick);


positive = false_positive_rate + ((likelihood) * prior) + (false_positive_rate * (1- prior)) # This gets the total probability for positive;




"""
Multiple tests.
A patient tests positive twice on independent tests (both 99% accurate, disease prevalence 1 in 10,000).
What is P(sick) after both tests? Use the posterior from the first test as the prior for the second.


test how many times it takes for the positive value to reach 90 percent certainity;

"""

prior = 1 / 10000   # The disease is rare; p(Sick)
likelihood = 0.99;  # The accuracy of test ; p(positive | sick);
false_positive_rate = 1 - likelihood # false positive; p(positive | not sick);




# print("The probability of having the disease after one test : ")
# print(result_one)

# # Now for the second test using the result of test one as the prior
# prior_second = result_one;

# positive_second = ((likelihood) * prior_second) + (false_positive_rate* ( 1- prior_second));
# result_two = (likelihood * prior_second) / positive_second;


# print("The probability of having the disease after two tests when the first one is positive : ")
# print(result_two);


counter = 0;
result = 0;
positive =  0;
while(result < 0.90):
    positive =  ((likelihood) * prior) + (false_positive_rate * (1- prior)) # This gets the total probability for positive;
    result = likelihood * prior  / positive;
    prior = result; # updating the prior
    counter+=1;
    print(result);
    print(counter)




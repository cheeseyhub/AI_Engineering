import math
from collections import defaultdict
"""
p(B) = p(B | A) * P(A) + P(B | not A ) * p(not A)

p(A | B) = Posterior Your updated belief about A after seeing evidence B
p(B | A) = How porbable the evidence B is if A is true
p(A)  = Prior Your belief about A before seeing any evidence.
p(b) = Evidence Total probability of seeing B under all the possibilities.



"""

def bayes(prior, likelihood, false_positive_rate):
    evidence = likelihood * prior + false_positive_rate * (1- prior);
    posterior = likelihood * prior / evidence;
    return posterior;

    
# result = bayes(prior=0.0001, likelihood=0.99, false_positive_rate=0.01)
# print(f"P(sick|positive) = {result:.4f}")








class NaiveBayes:
    def __init__(self,smoothing = 1.0):
        self.smoothing = smoothing;
        self.class_counts = defaultdict(int);
        self.word_counts = defaultdict(lambda: defaultdict(int));
        self.class_word_totals = defaultdict(int);
        self.vocab = set();

    
    # This function creates the vocabulary
    # Counts the number of spam and ham
    # class_word_totals stores the number of spam or ham
    # word_counts stores the label of the word and the amount 
    # of times its repeated.
        
    def train(self,documents, labels):
        for doc, label in zip(documents, labels):
            self.class_counts[label] +=1;
            words= doc.lower().split();
            for word in words:
                self.word_counts[label][word]+= 1;
                self.class_word_totals[label] +=1;
                self.vocab.add(word);

                
    def predict(self,document):
        words = [word for word in document.lower().split() if word in self.vocab];
        total_docs = sum(self.class_counts.values());
        vocab_size = len(self.vocab);
        best_class = None
        best_score = float("-inf");
        for cls in self.class_counts:
            score = math.log(self.class_counts[cls] / total_docs);
            for word in words:
                count = self.word_counts[cls].get(word,0);
                total = self.class_word_totals[cls];
                score += math.log((count + self.smoothing) / (total + self.smoothing + vocab_size));
            if score > best_score:
                best_score = score;
                best_class = cls;

                
        return best_class;

                







train_docs = [
    "win free money now",
    "free lottery ticket winner",
    "claim your prize today free",
    "urgent offer free cash",
    "congratulations you won free",
    "meeting tomorrow at noon",
    "project update attached",
    "can we schedule a call",
    "quarterly report review",
    "lunch on thursday sounds good",
    "team standup notes attached",
    "please review the pull request",
]

train_labels = [
    "spam", "spam", "spam", "spam", "spam",
    "ham", "ham", "ham", "ham", "ham", "ham", "ham",
]

classifier = NaiveBayes()
classifier.train(train_docs, train_labels)

test_messages = [
    "free money waiting for you",
    "meeting rescheduled to friday",
    "you won a free prize",
    "please review the attached report",
]

for msg in test_messages:
    print(f"  '{msg}' -> {classifier.predict(msg)}")

    


def show_top_words(classifier, word_class, n = 5):
    vocab_size = len(classifier.vocab);
    total = classifier.class_word_totals[word_class];
    probs = {};
    for word in classifier.vocab:
        count = classifier.word_counts[word_class].get(word, 0);
        probs[word] = (count + classifier.smoothing) /  (total + classifier.smoothing * vocab_size);

    sorted_words = sorted(probs.items() , key = lambda x : x[1] , reverse=True);
    for word, prob in sorted_words[:n]:
        print(f" { word} : {prob:.4f}");



print("Top spam words")
show_top_words(classifier, "spam");
print("Top ham words")
show_top_words(classifier, "spam");
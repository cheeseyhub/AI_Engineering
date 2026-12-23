"""
Add features. Extend the NaiveBayes class to also use message length (short/long) as a feature alongside word counts. Estimate 
P ( short ∣ spam)
P(short∣spam) and 
P (short ∣ ham)
P(short∣ham) from the training data and fold it into the prediction score.
"""
import math
from collections import defaultdict



def bayes(prior, likelihood, false_positive_rate):
    evidence = likelihood * prior + false_positive_rate * (1- prior);
    posterior = likelihood * prior / evidence;
    return posterior;

    
class NaiveBayes:
    def __init__(self,smoothing = 1):
        self.smoothing = smoothing;
        self.class_counts = defaultdict(int);
        self.word_counts = defaultdict(lambda: defaultdict(int));
        self.class_word_totals = defaultdict(int);
        self.class_length_threshold = 3;
        self.class_length = defaultdict(int)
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
            if len(words) > self.class_length_threshold:
                self.class_length[label] += 1;
            for word in words:
                self.word_counts[label][word]+= 1;
                self.class_word_totals[label] +=1;
                self.vocab.add(word);

                
    def predict(self,document):
        words = [word for word in document.lower().split() if word in self.vocab];
        total_docs = sum(self.class_counts.values());
        is_long = len(document.lower().split())> self.class_length_threshold;
        vocab_size = len(self.vocab);
        best_class = None
        best_score = float("-inf");
        for cls in self.class_counts:
            score = math.log(self.class_counts[cls] / total_docs);
            for word in words:
                count = self.word_counts[cls].get(word,0);
                total = self.class_word_totals[cls];
                score += math.log((count + self.smoothing ) / (total + self.smoothing * vocab_size));

            long_count = self.class_length[cls]
            len_count = long_count if is_long else ( self.class_counts[cls] - long_count);
            score += math.log((len_count + self.smoothing) / (self.class_counts[cls] + self.smoothing * 2))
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
    "The Class is Delayed",
    "We are going to be fixing the pipeline.",
    "We are going to have a competition today who every performs the best wins a prize",
]

for msg in test_messages:
    print(f"  '{msg}' -> {classifier.predict(msg)}")

    



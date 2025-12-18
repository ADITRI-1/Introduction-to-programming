import re
from collections import Counter
import random

def read_file(fname):
    try:
        with open(fname, 'r') as f:
            return f.read()
    except:
        print(f"Can't read file {fname}")
        return ""

def clean(txt):
    txt = txt.lower()
    txt = re.sub(r'[.,;:-]+', '.', txt)
    return txt

def count_words(txt):
    words = re.findall(r'\b\w+\b', txt.lower())
    tot = len(words)
    uniq = len(set(words))
    freq = Counter(words)
    top = freq.most_common(5)
    top_sum = sum(cnt for w, cnt in top)
    rand = random.sample(list(set(words)), min(5, len(set(words))))
    
    return tot, uniq, top, top_sum, rand

def count_sent(txt):
    sents = re.split(r'[.!?]+', txt)
    sents = [s.strip() for s in sents if s.strip()]
    tot = len(sents)
    
    bad = 0
    for s in sents:
        wc = len(re.findall(r'\b\w+\b', s))
        if wc > 35 or wc < 5:
            bad += 1
    
    return tot, bad

def count_punct(txt):
    return len(re.findall(r'[.,;:-]+', txt))

def get_score(txt):
    clean_txt = clean(txt)
    
    w_tot, w_uniq, top5, top_sum, rand = count_words(clean_txt)
    s_tot, s_bad = count_sent(clean_txt)
    p_cnt = count_punct(txt)
    
    if w_tot == 0:
        return 0, top5, rand
        
    f1 = w_uniq / w_tot
    f2 = top_sum / w_tot
    f3 = s_bad / s_tot if s_tot > 0 else 0
    f4 = p_cnt / w_tot
    f5 = 1 if w_tot > 750 else 0
    
    score = 4 + f1*6 + f2*6 - f3 - f4 - f5
    
    return score, top5, rand

# def _test():
#     txt1 = "Hello world world! This is a test. Hello again."
#     tot, uniq, top, top_sum, rand = count_words(txt1)
#     assert tot == 9
#     assert uniq == 7
#     assert top == [('hello', 2), ('world', 2), ('this', 1), ('is', 1), ('a', 1), ]
#     assert top_sum == 7
#     assert len(rand) <= 5

#     txt2 = "This is the first sentence. This is the second! Is this the third?"
#     tot, bad = count_sent(txt2)
#     assert tot == 3
#     assert bad == 2

#     txt3 = "Short. This is a very long sentence that exceeds the limit of thirty-five words. Short again."
#     tot, bad = count_sent(txt3)
#     assert tot == 3
#     assert bad == 2

# _test()


n = int(input("How many files? "))
files = [f"FILE{i}.txt" for i in range(1, n+1)]

with open('scores.txt', 'w') as out:
    for f in files:
        txt = read_file(f)
        if txt:
            score, top, rand = get_score(txt)
            
            out.write(f"{f}\n")
            out.write(f"score: {score:.2f}\n")
            out.write(f"Top words: {', '.join([w for w,_ in top])}\n")
            out.write(f"Random: {', '.join(rand)}\n\n")

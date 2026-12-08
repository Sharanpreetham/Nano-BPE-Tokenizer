"""Dependency-free byte pair encoding, distilled from TOKENIZER.ipynb."""
from collections import Counter
import argparse

def pairs(tokens):
    return Counter(zip(tokens,tokens[1:]))

def merge(tokens,pair,new_id):
    result=[]
    i=0
    while i<len(tokens):
        if i+1<len(tokens) and (tokens[i],tokens[i+1])==pair:
            result.append(new_id); i+=2
        else:
            result.append(tokens[i]); i+=1
    return result

class BytePairTokenizer:
    def __init__(self):
        self.merges={}
        self.vocab={i:bytes([i]) for i in range(256)}
    def train(self,text,merges=20):
        if merges<0: raise ValueError('merges must be nonnegative')
        self.__init__()
        tokens=list(text.encode('utf-8'))
        for i in range(merges):
            counts=pairs(tokens)
            if not counts: break
            pair=max(counts,key=counts.get)
            token_id=256+i
            tokens=merge(tokens,pair,token_id)
            self.merges[pair]=token_id
            self.vocab[token_id]=self.vocab[pair[0]]+self.vocab[pair[1]]
        return self
    def encode(self,text):
        tokens=list(text.encode('utf-8'))
        while len(tokens)>1:
            pair=min(pairs(tokens),key=lambda p:self.merges.get(p,float('inf')))
            if pair not in self.merges: break
            tokens=merge(tokens,pair,self.merges[pair])
        return tokens
    def decode(self,tokens):
        return b''.join(self.vocab[i] for i in tokens).decode('utf-8')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--text',default='banana bandana banana bandana')
    p.add_argument('--merges',type=int,default=8)
    a=p.parse_args()
    if a.merges<0: p.error('--merges must be nonnegative')
    tokenizer=BytePairTokenizer().train(a.text,a.merges)
    encoded=tokenizer.encode(a.text)
    print('UTF-8 bytes:',len(a.text.encode('utf-8')))
    print('BPE tokens:',len(encoded),encoded)
    print('Round trip:',tokenizer.decode(encoded)==a.text)

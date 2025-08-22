README.md

Name: Bennett Lincoln Project: 8Ks

RUNNING THE PROJECT LOCALLY:

This project must be run locally. After the repo has been cloned, using your package manager of choice, please install the required libraries listed in environment.yml. Below is some sample code that I would use, using Conda as a package manager:

conda env create -f environment.yml
conda activate classificiation8K

Note that I have named this environment classification in the classification8K.yml file

I will have to find a place to store the training data. For now, I will upload 3 examples of the stock price movement and 8K and run 3 models on these and compare them with the actual price movement. I am chosing BERT models because they are specially suited for classification tasks, as they only have an encoder.


The four models I will start with, are all available on huggingFace for free
    FinBERT (yiyanghkust/finbert-tone)
    RoBERTa-base (cardiffnlp/twitter-roberta-base-sentiment-latest)
    BERT-base-uncased
    DeBERTa (microsoft/deberta-base)

First we will start with running "python get_price.py" to get the change in price for all stocks after the 8Ks. This example using Disney, Bank of America, and Microsoft. You can see that Disney drops 2 percent, MSFT grows 8 percent, and BAC does not really change. This data would represent "SELL", "BUY", "No Change" for our classification models, so it is a great example.

(classification8K) belincoln@belincoln-ThinkPad-E16-Gen-1:~/repos/school/nlp/8Ks_classification$ python get_price.py
MSFT: Closed at $505.87 on 2025-07-23, Opened at $512.47 on 2025-07-25, Change: 1.30%
DIS: Closed at $118.32 on 2025-08-05, Opened at $115.75 on 2025-08-07, Change: -2.17%
MSFT: Closed at $512.57 on 2025-07-29, Opened at $555.23 on 2025-07-31, Change: 8.32%
BAC: Closed at $48.14 on 2025-07-23, Opened at $48.39 on 2025-07-25, Change: 0.52%

Summary of all results:
                   folder ticker filing_date  before_close  after_open  price_change_pct
0    DIS_8_6_2025_Morning    DIS  2025-08-06    118.320000  115.750000         -2.172075
1  MSFT_7_30_2025_Evening   MSFT  2025-07-30    512.570007  555.229980          8.322760
2   BAC_7_24_2025_Evening    BAC  2025-07-24     48.139999   48.389999          0.519319


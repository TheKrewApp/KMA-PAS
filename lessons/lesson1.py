# External
import pandas as pd

# Internal
from kma_pas.frequency import freq_rel, freq_abs
from kma_pas.io import save_csv, load_rdata



if __name__ == "__main__":
    rdata = load_rdata("data/Kojeni.RData") 
    df = rdata['Kojeni']
    save_csv(df, "kojeni.csv")
    hoch = df['Hoch']
    assert isinstance(hoch, pd.Series)

    print(freq_abs(hoch))
    print(freq_rel(hoch))

    df['Category'] = df['Hoch'].astype(str) + " z " + df['Porodnice'].astype(str).replace({'venkov': 'venkova'})
    categorized = df['Category']
    assert isinstance(categorized, pd.Series)
    

    abs_freq = freq_abs(categorized)




    


from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    dic = {"mean":0, "median":0, "mode":0}
    total = 0 
    for i in x:
        total = i + total

    mean = total/len(x)
    dic["mean"] = mean
    sortedx = np.sort(x)
    middle = int(len(sortedx)/2)
    
    if len(sortedx)%2 == 0:
        median= (sortedx[middle] + sortedx[middle-1]) / 2
    else:
        median = sortedx[middle]
    
    dic["median"] = median
    modal_dic = {}
    for i in x:
        if i in modal_dic:
            modal_dic[i]+= 1
        else:
            modal_dic[i] = 1
    modal_dic = dict(sorted(modal_dic.items()))
    dic["mode"] = max(modal_dic, key = modal_dic.get)
    return dic
    
        
        
            
            
        
    
    
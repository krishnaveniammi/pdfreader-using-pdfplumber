import pdfplumber
import pandas as pd 
import json

tables =[]

with pdfplumber.open("dummy_bank_statement.pdf") as pdf:
    for page_num , page in enumerate(pdf.pages, start =1):
        tables_on_pages = page.extract_tables({
            'vertical_strategy': 'text',
            'horizontal_strategy': 'text',
            'intersection_x_tolerance':10,
            'intersection_y_tolerance': 10
        })
        if tables_on_pages:
            for table in tables_on_pages:
                if table:
                    df = pd.DataFrame(table) # convert into dataframe 
                    if df.shape[0] >1:
                        df.columns = df.iloc[0] # set the first row as header
                        df = df[1:].reset_index(drop=True) # remove the first row from data
                    json_data = df.to_dict(orient = 'records') #convert dataframe to json
                    tables.append({
                        'page' : page_num,
                        'data' : json_data
                    })
print(json.dumps(tables, indent=4, ensure_ascii=False))                   
                    
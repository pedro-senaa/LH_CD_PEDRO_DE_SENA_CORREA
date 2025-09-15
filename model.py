import pickle
import pandas as pd
import sklearn as skl
import xgboost as xgb




# carrega final_df
with open('final_df.pkl', 'rb') as file:
    final_df = pickle.load(file)


# seleciona colunas a serem utilizadas no modelo
val_x = final_df[['Released_Year', 'Runtime', 'Meta_score', 'No_of_Votes', 'Gross']] 
val_y = final_df['IMDB_Rating']

# separa informações da tabela em 80% para treinamento, 20% para testagem 
x_train, x_test, y_train, y_test = skl.model_selection.train_test_split(
    val_x, 
    val_y,
    test_size = 0.2,
    random_state = 42
)

# processo do treinamento. !. Normaliza nossos dados. 2. Aplica o algorítmo xgboost
pipeline = skl.pipeline.Pipeline(steps=[
    ('scaler', skl.preprocessing.StandardScaler()),
    ('regressor', xgb.XGBRegressor(objective='reg:squarederror', n_estimators=1000, random_state=42))
])

# Treina o modelo
pipeline.fit(x_train, y_train)

# salva o modelo. Para ser utilizado em main.ipynb
with open('model.pkl', 'wb') as file:
    pickle.dump(pipeline, file)
    
    
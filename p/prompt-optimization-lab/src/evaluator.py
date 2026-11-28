import pandas as pd
from typing import List, Dict

def run_benchmark(questions: List[Dict[str, str]], client) -> pd.DataFrame:
    """
    Roda todas as estratégias contra uma lista de perguntas e retorna um DataFrame com os resultados.
    """
    from .strategies import Strategies
    
    results = []
    
    for q in questions:
        for strategy in Strategies.get_all():
            prompt = strategy.template.format(question=q["question"])
            answer = client.generate(prompt)
            
            results.append({
                "question": q["question"],
                "gold_answer": q["gold_answer"],
                "strategy": strategy.name,
                "model_answer": answer
            })
            
    return pd.DataFrame(results)

def calculate_accuracy(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula a taxa de acerto exato por estratégia."""
    
    df['match'] = df['model_answer'].str.lower().str.contains(df['gold_answer'].str.lower(), regex=False)
    return df.groupby('strategy')['match'].mean().reset_index(name='accuracy')

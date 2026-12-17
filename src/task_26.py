import pandas as pd
df_sim = pd.DataFrame(simulation_records)
df_sim.to_csv("data/simulations.csv", index=False, encoding="utf-8-sig")
print("💾 Сохранено в data/simulations.csv:", df_sim.shape)

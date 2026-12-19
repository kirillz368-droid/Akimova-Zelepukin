# Финансовый анализ активов
# Авторы: Акимова и Зелепукин

import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Выбор финансовых активов
tickers = ["BTC-USD", "AAPL", "MSFT"]

# Загрузка данных за последний год
data = yf.download(
    tickers,
    period="1y",
    auto_adjust=True
)["Close"].dropna()

# Расчёт доходности
returns = data.pct_change().dropna()

# Расчёт финансовых показателей
summary = pd.DataFrame({
    "Начальная цена": data.iloc[0],
    "Конечная цена": data.iloc[-1],
    "Доходность (%)":
        (data.iloc[-1] / data.iloc[0] - 1) * 100,
    "Волатильность (%)":
        returns.std() * 100,
    "Максимальная просадка (%)":
        (data / data.cummax() - 1).min() * 100
})

print("Финансовые показатели")
print(summary.round(2))

# Корреляционный анализ
correlation = returns.corr()

print("Матрица корреляции")
print(correlation.round(3))

# Скользящие средние
sma20 = data["BTC-USD"].rolling(20).mean()
sma50 = data["BTC-USD"].rolling(50).mean()

# Создание графиков
fig, ax = plt.subplots(3, 1, figsize=(14, 16))

# Сравнение доходности
growth = (data / data.iloc[0] - 1) * 100
growth.plot(ax=ax[0])

ax[0].set_title("Сравнение доходности активов")
ax[0].set_ylabel("Доходность, %")
ax[0].grid()

# Анализ стоимости Bitcoin
ax[1].plot(data["BTC-USD"], label="Bitcoin")
ax[1].plot(sma20, label="SMA 20")
ax[1].plot(sma50, label="SMA 50")

ax[1].set_title("Динамика стоимости Bitcoin")
ax[1].set_ylabel("Цена, USD")
ax[1].legend()
ax[1].grid()

# Анализ просадок
drawdown = (data / data.cummax() - 1) * 100
drawdown.plot(ax=ax[2])

ax[2].set_title("Просадки финансовых активов")
ax[2].set_ylabel("Просадка, %")
ax[2].grid()

plt.tight_layout()
plt.savefig("financial_analysis.png")
plt.show()

# Сохранение результатов
data.to_csv("prices.csv")
summary.to_csv("statistics.csv")
returns.to_csv("returns.csv")
correlation.to_csv("correlation.csv")

print("Финансовый анализ успешно завершён")

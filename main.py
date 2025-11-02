import pandas as pd
import numpy as np

import matplotlib.pyplot as plt

# normal_prices = np.random.normal(loc=25, scale=5, size=50)
# normal_prices = np.round(normal_prices, 1)
#
#
# df_normal = pd.DataFrame({"ElectricCarPrice_kAZN": normal_prices})
#
#
# df_normal.to_excel("normal_distribution.xlsx", index=False)
# print("Normal paylanma faylı yaradıldı: normal_distribution.xlsx")


# df_normal = pd.read_excel("normal_distribution.xlsx")
#
# print(df_normal.head())
#
# plt.hist(df_normal["ElectricCarPrice_kAZN"], bins=10, color='skyblue', edgecolor='black')
# plt.title("Normal Paylanma: Electric Cars Prices")
# plt.xlabel("Qiymət (min AZN)")
# plt.ylabel("Sayı")
# plt.show()
################################################################

# uniform_floors = np.random.randint(1, 6, size=50)
#
# df_uniform = pd.DataFrame({"HouseFloors": uniform_floors})
#
# df_uniform.to_excel("uniform_distribution.xlsx", index=False)
# print("Uniform paylanma faylı yaradıldı: uniform_distribution.xlsx")

# df_uniform = pd.read_excel("uniform_distribution.xlsx")
#
# print(df_uniform.head())
#
# plt.hist(df_uniform["HouseFloors"], bins=5, color='lightgreen', edgecolor='black')
# plt.title("Uniform Paylanma: House Floors")
# plt.xlabel("Mərtəbə sayı")
# plt.ylabel("Evlərin sayı")
# plt.show()



#########################################
#
# # Poisson nümunə (günlük müştəri sayı, λ=3)
# poisson_customers = np.random.poisson(lam=3, size=50)
#
# df_poisson = pd.DataFrame({"CustomersPerDay": poisson_customers})
#
# df_poisson.to_excel("poisson_distribution.xlsx", index=False)
# print("Poisson paylanma faylı yaradıldı: poisson_distribution.xlsx")




# df_poisson = pd.read_excel("poisson_distribution.xlsx")
#
#
# print(df_poisson.head())
#
#
# plt.hist(df_poisson["CustomersPerDay"], bins=10, color='salmon', edgecolor='black')
# plt.title("Poisson Paylanma: Customers Per Day")
# plt.xlabel("Günlük müştəri sayı")
# plt.ylabel("Günlərin sayı")
# plt.show()

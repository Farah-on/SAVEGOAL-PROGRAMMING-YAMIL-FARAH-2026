#INPUT
product_price = float(input("Precio del producto: "))
daily_savings_goal = float(input("Meta de ahorro diario: "))
daily_expenses = float(input("Gastos diarios: "))
total_money_saved = float(input("Dinero total ahorrado: "))
extra_spending = float(input("Gasto extra: "))
days_passed = int(input("Días transcurridos: "))
bonus_saving = float(input("Ahorro extra (bono): "))
notification_frequency = input("Frecuencia de notificaciones: ")
savings_goal_theme = input("Tema de la meta de ahorro: ")

#PROCESS
remaining_money = product_price - total_money_saved
estimated_days = remaining_money / daily_savings_goal
estimated_months = estimated_days / 30
savings_progress = (total_money_saved / product_price) * 100

#EXTRA SPENDING
gasto_extra = input("¿El usuario gastó dinero extra? (s/n): ")
if gasto_extra.lower() == "s":
    remaining_money = remaining_money + extra_spending
    estimated_days = remaining_money / daily_savings_goal
    estimated_months = estimated_days / 30

#BONUS SAVINGS
ahorro_bono = input("¿El usuario ahorró dinero extra (bono)? (s/n): ")
if ahorro_bono.lower() == "s":
    total_money_saved = total_money_saved + bonus_saving
    remaining_money = product_price - total_money_saved
    savings_progress = (total_money_saved / product_price) * 100
    estimated_days = remaining_money / daily_savings_goal
    estimated_months = estimated_days / 30

#NOTIFICATIONS AND REMINDERS
if estimated_days > 0:
    print("Keep saving! You are getting closer to your goal.")

#GOAL MANAGEMENT
cambia_precio = input("¿El usuario cambió el precio del producto? (s/n): ")
if cambia_precio.lower() == "s":
    product_price = float(input("Nuevo precio del producto: "))
    remaining_money = product_price - total_money_saved
    estimated_days = remaining_money / daily_savings_goal
    estimated_months = estimated_days / 30

#CUSTOMIZATION OPTIONS
user_preferences = notification_frequency
user_preferences = savings_goal_theme
# STORE user_preferences
print(f"Preferencias guardadas: {user_preferences}")

#MOTIVATION FEATURES
if savings_progress >= 25:
    print("25% of your goal completed!")
if savings_progress >= 50:
    print("Halfway to your goal!")

#SAVING RECOMMENDATIONS
if estimated_days > 180:
    recommended_saving = remaining_money / 90
    print(recommended_saving)

#MULTIPLE SAVINGS GOALS
goal_list = []
nueva_meta = input("¿El usuario quiere una nueva meta? (s/n): ")
if nueva_meta.lower() == "s":
    new_goal = input("Nombre de la nueva meta: ")
    goal_list.append(new_goal)
print(goal_list)

#OUTPUT
print("Dinero total ahorrado:", total_money_saved)
print("Dinero restante:", remaining_money)
print("Días estimados:", estimated_days)
print("Meses estimados:", estimated_months)
print("Progreso de ahorro:", savings_progress)
print("Días transcurridos:", days_passed)
print("Gasto extra:", extra_spending)
print("Ahorro extra (bono):", bonus_saving)

def create_account(accounts):
    """
    دریافت اطلاعات برای ایجاد یک حساب بانکی جدید.
    """
    while True:
        owner_name = input("نام صاحب حساب را وارد کنید: ").strip()
        if owner_name:
            break
        print("نام صاحب حساب نمی‌تواند خالی باشد. دوباره تلاش کنید.")

    while True:
        try:
            initial_balance = float(input(f"موجودی اولیه برای حساب {owner_name} را وارد کنید (به عدد): "))
            if initial_balance >= 0:
                break
            else:
                print("موجودی اولیه نمی‌تواند منفی باشد. دوباره تلاش کنید.")
        except ValueError:
            print("ورودی نامعتبر است. لطفاً یک عدد وارد کنید.")

    accounts[owner_name] = initial_balance
    print(f"✅ حساب {owner_name} با موجودی اولیه {initial_balance:,.0f} ریال ایجاد شد.")
    return accounts

def get_account_index(accounts, name):
    """
    بررسی وجود حساب بر اساس نام صاحب حساب.
    """
    if name in accounts:
        return name
    return None

def display_all_balances(accounts):
    """
    گزینه 1: نمایش موجودی همه حساب‌ها.
    """
    if not accounts:
        print("❌ هیچ حسابی در سیستم ثبت نشده است.")
        return

    print("\n===== 💰 موجودی همه حساب‌ها =====")
    for name, balance in accounts.items():
        print(f"**حساب:** {name} | موجودی: {balance:,.0f} ریال")
    print("====================================")

def deposit(accounts):
    """
    گزینه 2: سپرده‌گذاری در حساب.
    """
    if not accounts:
        print("❌ هیچ حسابی برای سپرده‌گذاری وجود ندارد.")
        return

    name = input("نام صاحب حسابی که می‌خواهید در آن سپرده‌گذاری کنید را وارد کنید: ").strip()
    account_name = get_account_index(accounts, name)

    if account_name:
        while True:
            try:
                amount = float(input("مبلغ سپرده‌گذاری را وارد کنید (به عدد): "))
                if amount > 0:
                    break
                else:
                    print("مبلغ سپرده باید مثبت باشد.")
            except ValueError:
                print("ورودی نامعتبر است. لطفاً یک عدد وارد کنید.")

        accounts[account_name] += amount
        print(f"✅ مبلغ {amount:,.0f} ریال با موفقیت به حساب {account_name} اضافه شد.")
        print(f"موجودی جدید: {accounts[account_name]:,.0f} ریال")
    else:
        print(f"❌ خطا: حساب با نام '{name}' یافت نشد.")

def withdraw(accounts):
    """
    گزینه 3: برداشت از حساب.
    """
    if not accounts:
        print("❌ هیچ حسابی برای برداشت وجود ندارد.")
        return

    name = input("نام صاحب حسابی که می‌خواهید از آن برداشت کنید را وارد کنید: ").strip()
    account_name = get_account_index(accounts, name)

    if account_name:
        current_balance = accounts[account_name]
        print(f"موجودی فعلی حساب {account_name}: {current_balance:,.0f} ریال")

        while True:
            try:
                amount = float(input("مبلغ برداشت را وارد کنید (به عدد): "))
                if amount > 0:
                    break
                else:
                    print("مبلغ برداشت باید مثبت باشد.")
            except ValueError:
                print("ورودی نامعتبر است. لطفاً یک عدد وارد کنید.")

        if amount <= current_balance:
            accounts[account_name] -= amount
            print(f"✅ مبلغ {amount:,.0f} ریال با موفقیت از حساب {account_name} برداشت شد.")
            print(f"موجودی جدید: {accounts[account_name]:,.0f} ریال")
        else:
            print(f"❌ خطا: موجودی کافی نیست. (موجودی شما: {current_balance:,.0f} ریال)")
    else:
        print(f"❌ خطا: حساب با نام '{name}' یافت نشد.")

def display_above_average(accounts):
    """
    گزینه 4: نمایش حساب‌هایی با موجودی بیشتر از میانگین.
    """
    if not accounts:
        print("❌ هیچ حسابی برای محاسبه میانگین وجود ندارد.")
        return

    total_balance = sum(accounts.values())
    average_balance = total_balance / len(accounts)

    print(f"\n===== 📊 حساب‌های با موجودی بالاتر از میانگین =====")
    print(f"**میانگین موجودی کل حساب‌ها:** {average_balance:,.0f} ریال")
    
    above_average_accounts = {
        name: balance 
        for name, balance in accounts.items() 
        if balance > average_balance
    }

    if above_average_accounts:
        for name, balance in above_average_accounts.items():
            print(f"**حساب:** {name} | موجودی: {balance:,.0f} ریال")
    else:
        print("هیچ حسابی موجودی بالاتر از میانگین ندارد.")
    print("=======================================================")


def run_bank_simulation():
    """
    تابع اصلی برای اجرای شبیه‌سازی بانک.
    """
    accounts = {}  # دیکشنری برای ذخیره حساب‌ها: {نام_صاحب: موجودی}

    print("🏦 خوش آمدید به سیستم شبیه‌سازی بانک.")

    # 1. گرفتن تعداد حساب‌ها
    while True:
        try:
            num_accounts = int(input("چند حساب بانکی می‌خواهید ایجاد کنید؟ (به عدد): "))
            if num_accounts >= 1:
                break
            else:
                print("لطفاً یک عدد صحیح مثبت وارد کنید.")
        except ValueError:
            print("ورودی نامعتبر است. لطفاً یک عدد صحیح وارد کنید.")

    # 2. ایجاد حساب‌ها
    for i in range(num_accounts):
        print(f"\n--- ایجاد حساب شماره {i + 1} از {num_accounts} ---")
        accounts = create_account(accounts)
    
    # 3. منوی عملیات
    while True:
        print("\n" + "="*30)
        print("===== ⚙️ منوی عملیات بانکی =====")
        print("1. نمایش موجودی همه حساب‌ها")
        print("2. سپرده‌گذاری در حساب")
        print("3. برداشت از حساب")
        print("4. نمایش حساب‌هایی با موجودی بیشتر از میانگین")
        print("5. خروج از برنامه")
        print("="*30)

        choice = input("لطفاً شماره گزینه مورد نظر را وارد کنید: ").strip()

        if choice == '1':
            display_all_balances(accounts)
        elif choice == '2':
            deposit(accounts)
        elif choice == '3':
            withdraw(accounts)
        elif choice == '4':
            display_above_average(accounts)
        elif choice == '5':
            print("\n👋 با تشکر از استفاده شما. برنامه خاتمه یافت.")
            break
        else:
            print("❌ ورودی نامعتبر. لطفاً یک عدد بین 1 تا 5 وارد کنید.")

# اجرای برنامه
run_bank_simulation()
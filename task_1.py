import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, item):
        if len(item) == 0 or len(item) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif item not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(item)
            self.__number_items += 1
    
    def delete_item_from_check(self, name):
        if name not in self.name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1
    
    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        if len(total) > 10:
            return sum(total) * 0.9
        else:
            return sum(total)

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])
        tax_sum = sum(total) * 0.2
        return tax_sum * 0.9 if len(total) > 10 else tax_sum

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])
        tax_sum = sum(total) * 0.1
        return tax_sum * 0.9 if len(total) > 10 else tax_sum

    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            telephone_num = int(telephone_number)
        except Exception:
            raise ValueError('Необходимо ввести цифры')
        else:
            if telephone_num >= 1000000000 and telephone_num <= 9999999999:
                return f'+7{telephone_number}'
            else:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
     
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [['часы', lambda x: x.hour], 
                ['минуты', lambda x: x.minute],
                ['день', lambda x: x.day],
                ['месяц', lambda x: x.month],
                ['год', lambda x: x.year]]
        for item in date:
            date_and_time.append(f'{item[0]}: {item[1](now)}')
        return date_and_time
          
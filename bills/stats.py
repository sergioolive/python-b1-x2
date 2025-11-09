# Write your imports here
from bills import *

import pandas as pd


class OrderType:
    # Do not change this enum
    ASC = 0
    DES = 1


class Statistics:
    def __init__(self, bills: list[Bill]):
        # Do not change this method
        self.bills = bills

    def find_top_sell_product(self) -> (Product, int):
        # diccionari amb totes les ocurrencies
        appearances = {}

        # per totes les factures
        for elem in self.bills:
            # per tots els productes
            for elem2 in elem.products:
                if elem2.product_id in appearances:
                    # actualitzem el diccionari amb els comptador d'ocurrencies
                    found = appearances[elem2.product_id]
                    found += 1
                    appearances.update({elem2.product_id:found})
                else:
                    # si no existeix, el posem com primer element amb comptador = 1
                    # if not set the first element with counter = 0
                    appearances.update({elem2.product_id:1})

        # una vegada tenim el diccionari omplert, busquem el que te el valor més gran
        max_value = max(appearances.values())

        # busquem els repetits amb el valor més gran
        temp_list=[]
        for key, value in appearances.items():
            if value == max_value:
                temp_list.append((key, value))

        # busquem el producte associat a la key       
        temp_elem = "" 
        for elem in self.bills:
            for elem2 in elem.products:
                if temp_list[0][0] == elem2.product_id:
                    temp_elem = elem2
        
        #finalment retornem la tupla desitjada
        return (temp_elem, max_value)

    def find_top_two_sellers(self) -> list:
        # totals per venedor
        total_bills_per_seller = {}
        total_bill_amount = 0.0

        for bill in self.bills:
                total_individual_bill = bill.calculate_total()
                
                # si existeix actualitzem el total
                if bill.seller.dni in total_bills_per_seller:
                    found = total_bills_per_seller[bill.seller.dni]
                    total_bill_amount = found + total_individual_bill
                    total_bills_per_seller.update({bill.seller.dni:total_bill_amount})
                else:
                    # si no existeix, el posem com primer element amb comptador = 1
                    total_bills_per_seller.update({bill.seller.dni:total_individual_bill})

        # a partir del diccionari amb els totals per venedor, busquem els 2 més top amb 1 dataframe
        # ordenat per la clau i amb una columna com a "value"
        dataframe = pd.DataFrame.from_dict(total_bills_per_seller, orient="index", columns=["Value"])

        # ordenem per la columna "value" ascendent
        dataframe2 = dataframe.sort_values(by="Value", ascending=True)

        #obtenim els objectes sellers, per retornar-los
        list_top_sellers = []
        # obtenim les 2 últimes files del dataframe ordenat, que són els 2 
        # registres amb més vendes
        top2sellers = dataframe2.tail(2).iloc[::-1]
        found_seller = False

        for topseller in top2sellers.iterrows():
            for bill in self.bills:
                if bill.seller.dni == topseller[0]:
                    if not found_seller:
                        list_top_sellers.append(bill.seller)
                        found_seller = True
            found_seller = False

        return list_top_sellers


    def find_buyer_lowest_total_purchases(self) -> (Buyer, float):
        # diccionari amb el seller i els seus totals
        dict_buyers = {}
        total_prod = 0.0
        total_amount = 0.0

        for bill in self.bills:
            for prod in bill.products:
                total_prod = prod.calculate_total()
                if bill.buyer.dni in dict_buyers:
                    # actualitzar total del buyer trobat
                    #dict_sellers[prod.product_id]
                    total_amount = 0.0
                    total_amount = total_prod + dict_buyers[bill.buyer.dni]
                    dict_buyers.update({bill.buyer.dni:total_amount})
                else:
                    # inserir primer total
                    dict_buyers.update({bill.buyer.dni:total_prod})

        # creem dataframe a partir del dicccionari i ordenem per ordre ascendent
        dataframe = pd.DataFrame.from_dict(dict_buyers, orient="index", columns=["Value"])
        # ordenem per la columna "value" ascendent
        dataframe2 = dataframe.sort_values(by="Value", ascending=True)

        # agafem el primer element del dataframe, que es el que te l'import més petit
        temp_buyer = ""
        tuple_buyer = ()
        for lowest_buyer, valor in dataframe2.iterrows():
            temp_buyer = lowest_buyer
            temp_valor = float(valor["Value"])
            break

        #obtenim l'objecte buyer a partir de la dada temp_buyer
        for bill in self.bills:
            if bill.buyer.dni == temp_buyer:
                #tuple_buyer = (bill.buyer, lowest_buyer[1])
                tuple_buyer = (bill.buyer, temp_valor)
                break

        return tuple_buyer


    def order_products_by_tax(self, order_type: OrderType) -> tuple:
        # total de taxes d'un producte
        total_taxes_prod = 0.0
        # total de taxes de tots els productes en 1 factura
        total_temp = 0.0
        # diccionari amb producte i els seus totals
        dict_prods = {}

        for bill in self.bills:
            for product in bill.products:
                total_taxes_prod = product.calculate_total_taxes()
                if product.product_id in dict_prods:
                    # agafem el total del diccionari i l'actualitzem
                    total_temp = dict_prods[product.product_id]
                    total_temp = total_temp + total_taxes_prod
                    dict_prods.update({product.product_id: total_temp})
                else:
                    dict_prods.update({product.product_id: total_taxes_prod})

        # a partir del diccionari obtenim el dataframe
        # ordenat per la clau i amb una columna com a "value"
        # ordenat en ordre segons indica el paràmetre order_type

        dataframe = pd.DataFrame.from_dict(dict_prods, orient="index", columns=["Value"])
        # ordenem per la columna "value" ascendent
        if order_type == 0:
            dataframe2 = dataframe.sort_values(by="Value", ascending=True)
        if order_type == 1:
            dataframe2 = dataframe.sort_values(by="Value", ascending=False)

        # a partir del dataframe obtenim l'objecte product per construir la llista de tuples
        list_products = []
        found_product = False
        for elem, valor in dataframe2.iterrows():
            for bill in self.bills:
                for product in bill.products:
                    if product.product_id == elem:
                        if not found_product:
                            #list_products.append((product, elem[1].values))
                            list_products.append((product, float(valor["Value"])))
                            found_product = True
                            break
            found_product = False

        return list_products



    def show(self):
        # Do not change this method
        print("Bills")
        for bill in self.bills:
            bill.print()

from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime
import json

# Create your views here.
@method_decorator(csrf_exempt, name="dispatch")
class BMIView(View):
    def post(self, request):
        data = json.loads(request.body)
        height = data.get("height")
        weight = data.get("weight")
        height_m = height / 100
        bmi = round(weight / (height_m ** 2), 2)
        return JsonResponse({
            "height": height,
            "weight": weight,
            "bmi": bmi
        })

@method_decorator(csrf_exempt, name="dispatch")
class AgeView(View):
    def post(self, request):
        data = json.loads(request.body)
        birth_year = data.get("birth_year")
        current_year = datetime.now().year
        return JsonResponse({
            "age": current_year - birth_year
        })

@method_decorator(csrf_exempt, name="dispatch")
class PercentageView(View):
    def post(self, request):
        data = json.loads(request.body)
        marks_obtained = data.get("marks_obtained")
        total_marks = data.get("total_marks")
        return JsonResponse({
            "percentage": (marks_obtained/total_marks) * 100
        })

# simple interest = (principal amount * rate * time) / 100
@method_decorator(csrf_exempt, name="dispatch")
class SimpleInterestView(View):
    def post(self, request):
        data = json.loads(request.body)
        principal = data.get("principal")
        rate = data.get("rate")
        time = data.get("time")
        simple_interest = (principal * rate * time) / 100
        return JsonResponse({
            "principal": principal,
            "rate": rate,
            "time": time,
            "simple_interest": simple_interest
        })

# electricity bill = units * rate
@method_decorator(csrf_exempt, name="dispatch")
class ElectricityBillView(View):
    def post(self, request):
        data = json.loads(request.body)
        units = data.get("units")
        rate = data.get("rate")
        electricity_bill = units * rate
        return JsonResponse({
            "units": units,
            "rate": rate,
            "bill": electricity_bill,
        })

@method_decorator(csrf_exempt, name="dispatch")
class DiscountView(View):
    def post(self, request):
        data = json.loads(request.body)
        price = data.get("price")
        discount_percentage = data.get("discount_percentage")
        discount = (price * discount_percentage)/100
        final_price = price - discount
        return JsonResponse({
            "price": price,
            "discount_percentage": discount_percentage,
            "discount_amount": discount,
            "final_price": final_price
        })

@method_decorator(csrf_exempt, name="dispatch")
class ProfitView(View):
    def post(self, request):
        data = json.loads(request.body)
        cost_price = data.get("cost_price")
        selling_price = data.get("selling_price")
        profit = selling_price - cost_price
        return JsonResponse({
            "cost_price": cost_price,
            "selling_price": selling_price,
            "profit": profit
        })

@method_decorator(csrf_exempt, name="dispatch")
class SalaryView(View):
    def post(self, request):
        data = json.loads(request.body)
        basic_salary = data.get("basic_salary")
        bonus = data.get("bonus")
        deduction = data.get("deduction")
        net_salary = basic_salary + bonus - deduction
        return JsonResponse({
            "basic_salary": basic_salary,
            "bonus": bonus,
            "deduction": deduction,
            "net_salary": net_salary
        })

@method_decorator(csrf_exempt, name="dispatch")
class TimeConvertView(View):
    def post(self, request):
        data = json.loads(request.body)
        hours = data.get("hours")
        minutes = hours * 60
        seconds = minutes * 60
        return JsonResponse({
            "hours": hours,
            "minutes": minutes,
            "seconds": seconds
        })

@method_decorator(csrf_exempt, name="dispatch")
class FuelCostCalculateView(View):
    def post(self, request):
        data = json.loads(request.body)
        distance = data.get("distance")
        mileage = data.get("mileage")
        fuel_price = data.get("fuel_price")
        fuel_required = distance / mileage
        total_cost = fuel_required * fuel_price
        return JsonResponse({
            "distance": distance,
            "mileage": mileage,
            "fuel_price": fuel_price,
            "fuel_required": fuel_required,
            "total_cost": total_cost
        })

@method_decorator(csrf_exempt, name="dispatch")
class ProductProfitView(View):
    def post(self, request):
        data = json.loads(request.body)
        cost_price = data.get("cost_price")
        selling_price = data.get("selling_price")
        quantity = data.get("quantity")
        total_cost = cost_price * quantity
        total_sales = selling_price * quantity
        profit = total_sales - total_cost
        return JsonResponse({
            "cost_price": cost_price,
            "selling_price": selling_price,
            "quantity": quantity,
            "total_cost": total_cost,
            "total_sales": total_sales,
            "profit": profit
        })

@method_decorator(csrf_exempt, name="dispatch")
class WorkSalaryView(View):
    def post(self, request):
        data = json.loads(request.body)
        hours_worked = data.get("hours_worked")
        regular_hours = data.get("regular_hours")
        hourly_rate = data.get("hourly_rate")
        overtime_rate = data.get("overtime_rate")
        regular_pay = regular_hours * hourly_rate
        overtime_hours = hours_worked - regular_hours
        overtime_pay = overtime_hours * overtime_rate
        total_salary = regular_pay + overtime_pay
        return JsonResponse({
            "hours_worked": hours_worked,
            "regular_hours": regular_hours,
            "hourly_rate": hourly_rate,
            "overtime_rate": overtime_rate,
            "regular_pay": regular_pay,
            "overtime_hours": overtime_hours,
            "overtime_pay": overtime_pay,
            "total_salary": total_salary
        })

@method_decorator(csrf_exempt, name="dispatch")
class AgeDetailsView(View):
    def post(self, request):
        data = json.loads(request.body)
        age = data.get("age")
        months = age * 12
        weeks = age * 52
        days = age * 365
        return JsonResponse({
            "age": age,
            "months": months,
            "weeks": weeks,
            "days": days,
        })


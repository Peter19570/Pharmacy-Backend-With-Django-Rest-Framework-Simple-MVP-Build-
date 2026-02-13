from rest_framework.pagination import PageNumberPagination


class ProductPagination(PageNumberPagination):
    page_size = 15


class SaleReversalPagination(PageNumberPagination):
    page_size = 10


class SalePagination(PageNumberPagination):
    page_size = 20

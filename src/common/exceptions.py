class DomainError(Exception):
    """
    Base exception for business logic.
    """


class ValidationError(DomainError):
    """
    Raised when business validation fails.
    """


class BusinessRuleError(DomainError):
    """
    Raised when a business rule is violated.
    """

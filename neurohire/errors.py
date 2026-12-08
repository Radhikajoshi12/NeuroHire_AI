
class NeuroHireError(Exception):
    """Base exception for user-facing NeuroHire errors."""


class ConfigurationError(NeuroHireError):
    """Invalid or missing application configuration."""


class ResumeError(NeuroHireError):
    """Resume parsing or validation error."""


class AssessmentError(NeuroHireError):
    """Assessment workflow error."""

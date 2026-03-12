# Sample Partial Requirements Input

Domain: Online course subscription platform

Known business statements:

- A learner can browse courses and enroll after payment succeeds.
- An instructor can create and update course content.
- A learner can request a refund within 7 days if the course progress is below 20%.
- Admin can suspend instructors violating policy.
- We need auditability for enrollment and refund decisions.

Known actors:

- Learner
- Instructor
- Admin
- Payment gateway (external)

Known entities (incomplete):

- User
- Course
- Enrollment
- Payment
- RefundRequest

Current issue:

- Requirements are incomplete and inconsistent.
- Several use cases mention actions without explicit entity operations.
- We need a complete functional requirements set with traceable CRUD evidence.

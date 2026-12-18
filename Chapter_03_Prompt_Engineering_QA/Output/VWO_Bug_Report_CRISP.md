# Hypothetical training example

## 1. Title

**[Login] Empty password submission proceeds without visible validation feedback**

## 2. Environment

- Application: `https://app.vwo.com/`
- Browser/version: Not supplied.
- Operating system: Not supplied.
- Build: Not supplied.
- Execution time: Not supplied.

## 3. Preconditions

- User is logged out.
- A registered test account is available.

## 4. Test Data

- Email: `<registered_test_email>`
- Password: Empty

## 5. Steps to Reproduce

1. Open `https://app.vwo.com/`.
2. Enter `<registered_test_email>` in the email field.
3. Leave the password field empty.
4. Submit the login form.

## 6. Expected Result

Because password is mandatory, the form should not proceed as a successful login when the password is empty. Appropriate validation feedback should be visible. The exact wording is not specified.

## 7. Actual Result

The form submits, but no visible validation feedback appears.

## 8. Reproducibility

Reproduced in 3 out of 3 attempts, according to the supplied training scenario.

## 9. Suggested Severity

**Provisional — Medium.** The reported behavior affects a mandatory login field and may leave the user without visible guidance. Impact beyond this observation, including whether authentication is actually attempted or access is granted, is not supplied and should be confirmed before final severity assignment.

## 10. Attachments

Not provided.

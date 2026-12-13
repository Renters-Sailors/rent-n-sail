from api_model import ApiModel
from auth.passkey import AuthenticatorAssertionResponse, PasskeyAssertion


class PasskeyLoginRequest(ApiModel):
    assertion: PasskeyAssertion | None = None

    def to_authentication_response(self) -> AuthenticatorAssertionResponse:
        return AuthenticatorAssertionResponse(response=self.assertion)

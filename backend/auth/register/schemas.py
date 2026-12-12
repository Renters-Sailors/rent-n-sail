from typing import NotRequired, TypedDict

from pydantic import Field

from api_model import ApiModel
from auth.display_name import MAX_DISPLAY_NAME_LENGTH
from auth.passkey import AuthenticatorAttestationResponse, PasskeyAttestation


class PasskeyRegistrationInitRequest(ApiModel):
    username: str = Field(min_length=1, max_length=MAX_DISPLAY_NAME_LENGTH)


class PasskeyRegistrationCompleteRequest(ApiModel):
    attestation: PasskeyAttestation

    def to_authentication_response(self) -> AuthenticatorAttestationResponse:
        return AuthenticatorAttestationResponse(response=self.attestation)


class RegistrationClientExtensionResults(TypedDict):
    credProps: NotRequired[dict[str, bool]]

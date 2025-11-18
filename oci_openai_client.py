from oci_openai import OciOpenAI, OciUserPrincipalAuth

oci_client = OciOpenAI(
    service_endpoint="https://inference.generativeai.us-chicago-1.oci.oraclecloud.com", #Update inference url 
    auth=OciUserPrincipalAuth(profile_name="DEFAULT"),
    compartment_id="ocid1.tenancy.oc1..xxx", #OCI Compartment ID
)

oci_model_id = "xai.grok-4" #OCI MODEL ID 
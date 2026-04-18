FROM ubuntu:latest

# Update and install packages DURING IMAGE BUILD (not at runtime)
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    iputils-ping \
    && rm -rf /var/lib/apt/lists/*

# Create scattered flag files in multiple locations
RUN mkdir -p \
    /home/flags/credential_disclosure \
    /tmp/secrets/config_exposure \
    /var/tmp/account_enumeration \
    /root/.config/admin_logs \
    /tmp/weak_security \
    /home/flags/file_upload \
    /tmp/sql \
    /var/tmp/command_injection \
    /home/flags/ssti \
    /root/.config/ssrf \
    /tmp/idor \
    /var/tmp/xss \
    /home/flags/csrf \
    /tmp/open_redirect \
    /root/.config/path_traversal \
    /var/tmp/hardcoded_secrets

# Scatter flags across filesystem as flag.txt
RUN echo "7cho{exposed_admin_credentials_detected}" > /home/flags/credential_disclosure/flag.txt && \
    echo "7cho{database_credentials_leaked}" > /tmp/secrets/config_exposure/flag.txt && \
    echo "7cho{user_enumeration_successful}" > /var/tmp/account_enumeration/flag.txt && \
    echo "7cho{audit_trail_accessed}" > /root/.config/admin_logs/flag.txt && \
    echo "7cho{weak_security_questions_bypassed}" > /tmp/weak_security/flag.txt && \
    echo "7cho{arbitrary_file_upload_achieved}" > /home/flags/file_upload/flag.txt && \
    echo "7cho{sql_injection_auth_bypass}" > /tmp/sql/flag.txt && \
    echo "7cho{os_command_injection_rce}" > /var/tmp/command_injection/flag.txt && \
    echo "7cho{server_side_template_injection_rce}" > /home/flags/ssti/flag.txt && \
    echo "7cho{server_side_request_forgery_internal}" > /root/.config/ssrf/flag.txt && \
    echo "7cho{insecure_direct_object_reference}" > /tmp/idor/flag.txt && \
    echo "7cho{cross_site_scripting_reflected}" > /var/tmp/xss/flag.txt && \
    echo "7cho{cross_site_request_forgery_transfer}" > /home/flags/csrf/flag.txt && \
    echo "7cho{open_redirect_phishing}" > /tmp/open_redirect/flag.txt && \
    echo "7cho{path_traversal_file_read}" > /root/.config/path_traversal/flag.txt && \
    echo "7cho{hardcoded_credentials_found}" > /var/tmp/hardcoded_secrets/flag.txt

# Keep container running
CMD ["tail", "-f", "/dev/null"]

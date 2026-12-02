"""CrowdStrike Falcon Container Vulnerabilities API interface class.

 _______                        __ _______ __        __ __
|   _   .----.-----.--.--.--.--|  |   _   |  |_.----|__|  |--.-----.
|.  1___|   _|  _  |  |  |  |  _  |   1___|   _|   _|  |    <|  -__|
|.  |___|__| |_____|________|_____|____   |____|__| |__|__|__|_____|
|:  1   |                         |:  1   |
|::.. . |   CROWDSTRIKE FALCON    |::.. . |    FalconPy
`-------'                         `-------'

OAuth2 API - Customer SDK

This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
of the public at large and to the detriment of our heirs and
successors. We intend this dedication to be an overt act of
relinquishment in perpetuity of all present and future rights to this
software under copyright law.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
OTHER DEALINGS IN THE SOFTWARE.

For more information, please refer to <https://unlicense.org>
"""
from typing import Dict, Union
from ._util import force_default, process_service_request
from ._result import Result
from ._service_class import ServiceClass
from ._endpoint._container_vulnerabilities import _container_vulnerabilities_endpoints as Endpoints


class ContainerVulnerabilities(ServiceClass):
    """The only requirement to instantiate an instance of this class is one of the following.

    - a valid client_id and client_secret provided as keywords.
    - a credential dictionary with client_id and client_secret containing valid API credentials
      {
          "client_id": "CLIENT_ID_HERE",
          "client_secret": "CLIENT_SECRET_HERE"
      }
    - a previously-authenticated instance of the authentication service class (oauth2.py)
    - a valid token provided by the authentication service class (oauth2.py)
    """

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerability_counts_by_active_exploited(self: object,
                                                      parameters: dict = None,
                                                      **kwargs
                                                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Aggregate count of vulnerabilities grouped by actively exploited.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadVulnerabilityCountByActivelyExploited

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters:
              ai_related                   base_os
              cid                          cisa_kev_date_added
              cisa_kev_date_due            container_id
              container_running_status     containers_impacted_range
              cps_rating                   cve_id
              cvss_score                   description
              exploited_status             exploited_status_name
              fix_status                   image_digest
              image_id                     images_impacted_range
              include_base_image_vuln      index_digest
              is_on_cisa_kev               package_name_version
              registry                     repository
              severity                     tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilityCountByActivelyExploited",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerability_counts_by_cps_rating(self: object,
                                                parameters: dict = None,
                                                **kwargs
                                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Aggregate count of vulnerabilities grouped by csp_rating.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadVulnerabilityCountByCPSRating

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters:
              ai_related                   base_os
              cid                          cisa_kev_date_added
              cisa_kev_date_due            container_id
              container_running_status     containers_impacted_range
              cps_rating                   cve_id
              cvss_score                   description
              exploited_status             exploited_status_name
              fix_status                   image_digest
              image_id                     images_impacted_range
              include_base_image_vuln      index_digest
              is_on_cisa_kev               package_name_version
              registry                     repository
              severity                     tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilityCountByCPSRating",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerability_counts_by_cvss_score(self: object,
                                                parameters: dict = None,
                                                **kwargs
                                                ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Aggregate count of vulnerabilities grouped by cvss score.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadVulnerabilityCountByCVSSScore

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters:
              ai_related                   base_os
              cid                          cisa_kev_date_added
              cisa_kev_date_due            container_id
              container_running_status     containers_impacted_range
              cps_rating                   cve_id
              cvss_score                   description
              exploited_status             exploited_status_name
              fix_status                   image_digest
              image_id                     images_impacted_range
              include_base_image_vuln      index_digest
              is_on_cisa_kev               package_name_version
              registry                     repository
              severity                     tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilityCountByCVSSScore",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerability_counts_by_severity(self: object,
                                              parameters: dict = None,
                                              **kwargs
                                              ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Aggregate count of vulnerabilities grouped by severity.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadVulnerabilityCountBySeverity

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters:
              ai_related                   base_os
              cid                          cisa_kev_date_added
              cisa_kev_date_due            container_id
              container_running_status     containers_impacted_range
              cps_rating                   cve_id
              cvss_score                   description
              exploited_status             exploited_status_name
              fix_status                   image_digest
              image_id                     images_impacted_range
              include_base_image_vuln      index_digest
              is_on_cisa_kev               package_name_version
              registry                     repository
              severity                     tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilityCountBySeverity",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerability_count(self: object,
                                 parameters: dict = None,
                                 **kwargs
                                 ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Aggregate count of vulnerabilities.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/container-vulnerabilities/ReadVulnerabilityCount

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters:
              ai_related                   base_os
              cid                          cisa_kev_date_added
              cisa_kev_date_due            container_id
              container_running_status     containers_impacted_range
              cps_rating                   cve_id
              cvss_score                   description
              exploited_status             exploited_status_name
              fix_status                   image_digest
              image_id                     images_impacted_range
              include_base_image_vuln      index_digest
              is_on_cisa_kev               package_name_version
              registry                     repository
              severity                     tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilityCount",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerabilities_by_count(self: object,
                                      parameters: dict = None,
                                      **kwargs
                                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Retrieve top x vulnerabilities with the most impacted images.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadVulnerabilitiesByImageCount

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters: cid, cve_id, registry, repository,tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilitiesByImageCount",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_vulnerabilities_by_pub_date(self: object,
                                         parameters: dict = None,
                                         **kwargs
                                         ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Retrieve top x vulnerabilities with the most recent publication date.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadVulnerabilitiesPublicationDate

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters: cid, cve_id, registry, repository,tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadVulnerabilitiesPublicationDate",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_combined_vulnerability_detail(self: object,
                                           parameters: dict = None,
                                           **kwargs
                                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Retrieve vulnerability details related to an image.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadCombinedVulnerabilitiesDetails

        Keyword arguments
        -----------------
        id : str
            Image UUID.
        filter : str
            Filter the vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported vulnerability filters:
              cid                 exploited_status_name
              cps_rating          is_zero_day
              cve_id              remediation_available
              cvss_score          severity
              exploited_status    include_base_image_vuln
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadCombinedVulnerabilitiesDetails",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_combined_vulnerabilities_info(self: object,
                                           parameters: dict = None,
                                           **kwargs
                                           ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Retrieve vulnerability and package related info for this customer.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#
        /container-vulnerabilities/ReadCombinedVulnerabilitiesInfo

        Keyword arguments
        -----------------
        cve_id : str
            Vulnerability CVE ID.
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadCombinedVulnerabilitiesInfo",
            keywords=kwargs,
            params=parameters
            )

    @force_default(defaults=["parameters"], default_types=["dict"])
    def read_combined_vulnerabilities(self: object,
                                      parameters: dict = None,
                                      **kwargs
                                      ) -> Union[Dict[str, Union[int, dict]], Result]:
        """Retrieve vulnerability and aggregate data filtered by the provided FQL.

        HTTP Method: GET

        Swagger URL
        -----------
        https://assets.falcon.crowdstrike.com/support/api/swagger.html#/container-vulnerabilities/ReadCombinedVulnerabilities

        Keyword arguments
        -----------------
        filter : str
            Filter vulnerabilities using a query in Falcon Query Language (FQL). String.
            Supported filters:
              ai_related                   base_os
              cid                          cisa_kev_date_added
              cisa_kev_date_due            container_id
              container_running_status     containers_impacted_range
              cps_rating                   cve_id
              cvss_score                   description
              exploited_status             exploited_status_name
              fix_status                   image_digest
              image_id                     images_impacted_range
              include_base_image_vuln      index_digest
              is_on_cisa_kev               package_name_version
              registry                     repository
              severity                     tag
        limit : int
            The upper-bound on the number of records to retrieve.
        offset : int
            The offset from where to begin.
        sort : str
            The fields to sort the records on. String.
            Supported columns:
              cisa_kev_date_added    cisa_kev_date_due
              cps_current_rating     cve_id
              cvss_score             description
              images_impacted        is_on_cisa_kev
              packages_impacted      severity
        parameters : dict
            Full parameters payload. Not required if using other keywords.

        This method only supports keywords for providing arguments.

        Returns
        -------
        dict
            Dictionary object containing API response.
        """
        return process_service_request(
            calling_object=self,
            endpoints=Endpoints,
            operation_id="ReadCombinedVulnerabilities",
            keywords=kwargs,
            params=parameters
            )

    ReadCombinedVulnerabilities = read_combined_vulnerabilities
    ReadCombinedVulnerabilitiesInfo = read_combined_vulnerabilities_info
    ReadCombinedVulnerabilitiesDetails = read_combined_vulnerability_detail
    ReadVulnerabilitiesPublicationDate = read_vulnerabilities_by_pub_date
    ReadVulnerabilitiesByImageCount = read_vulnerabilities_by_count
    ReadVulnerabilityCount = read_vulnerability_count
    ReadVulnerabilityCountBySeverity = read_vulnerability_counts_by_severity
    ReadVulnerabilityCountByCPSRating = read_vulnerability_counts_by_cps_rating
    ReadVulnerabilityCountByCVSSScore = read_vulnerability_counts_by_cvss_score
    ReadVulnerabilityCountByActivelyExploited = read_vulnerability_counts_by_active_exploited
    read_vulnerability_counts_by_actively_exploited = read_vulnerability_counts_by_active_exploited

@backend
Feature: Injecting user snippets

  Scenario: Only active snippets matching the requested page are injected
    Given the following snippets:
      | name     | type | match    | active | code                   |
      | map      | js   | ^/map/   | yes    | window.mapReady = true; |
      | admin    | css  | ^/admin/ | yes    | body { color: red; }   |
      | inactive | js   | ^/map/   | no     | window.disabled = true; |
    When the HTML page "/map/1/" is returned
    Then only the "map" snippet is injected

  Scenario Outline: Insert supported snippets at the configured position
    Given a "<type>" snippet configured for "<position>"
    When the HTML page "/map/1/" is returned
    Then the snippet is inserted at "<position>"

    Examples:
      | type | position   |
      | js   | head_start |
      | css  | head_end   |
      | xml  | body_start |
      | js   | body_end   |

  Scenario: Leave non-HTML responses unchanged
    Given a "js" snippet configured for "head_end"
    When a JSON response is returned
    Then the JSON response is unchanged

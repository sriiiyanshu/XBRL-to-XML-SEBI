from lxml import etree
import hashlib

# CONFIG: Load namespaces
NS_MAP = {
    'xbrli': 'http://www.xbrl.org/2003/instance',
    'brsr': 'https://www.sebi.gov.in/xbrl/BRSR/2025-05-31/in-capmkt/in-capmkt-ent', # Update per year
    'iso4217': 'http://www.xbrl.org/2003/iso4217'
}

class ContextFactory:
    def __init__(self, root_element):
        self.root = root_element
        self.created_contexts = {} # Cache to prevent duplicates

    def get_or_create_context(self, cin, start_date, end_date, dimensions):
        """
        Generates a unique Context ID based on the combination of:
        Who (CIN) + When (Dates) + What (Dimensions)
        """
        
        # 1. Generate a Unique Key (Hash) for this combination
        # We sort dimensions to ensure {"A":1, "B":2} == {"B":2, "A":1}
        dim_key = str(sorted(dimensions.items())) if dimensions else ""
        unique_string = f"{cin}_{start_date}_{end_date}_{dim_key}"
        context_id = f"ctx_{hashlib.md5(unique_string.encode()).hexdigest()[:8]}"

        # 2. Return if already exists in XML
        if context_id in self.created_contexts:
            return context_id

        # 3. Build the Context XML Element
        context_elem = etree.SubElement(self.root, f"{{{NS_MAP['xbrli']}}}context", id=context_id)

        # --- ENTITY ---
        entity = etree.SubElement(context_elem, f"{{{NS_MAP['xbrli']}}}entity")
        identifier = etree.SubElement(entity, f"{{{NS_MAP['xbrli']}}}identifier", scheme="http://www.sebi.gov.in/cin")
        identifier.text = cin

        # --- DIMENSIONS (The Hard Part) ---
        # If this fact belongs to a table (e.g., Director List), add the segment
        if dimensions:
            segment = etree.SubElement(entity, f"{{{NS_MAP['xbrli']}}}segment")
            for axis, member in dimensions.items():
                # <xbrli:explicitMember dimension="brsr:DirectorAxis">brsr:MrSharma</xbrli:explicitMember>
                explicit = etree.SubElement(segment, f"{{{NS_MAP['xbrli']}}}explicitMember", dimension=axis)
                explicit.text = member

        # --- PERIOD ---
        period = etree.SubElement(context_elem, f"{{{NS_MAP['xbrli']}}}period")
        
        # Logic: Instant (As Of) vs Duration (For Year Ended)
        # Note: You can add logic here to check 'period_type' from your map
        startDate = etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}startDate")
        startDate.text = str(start_date)
        endDate = etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}endDate")
        endDate.text = str(end_date)

        # Cache it
        self.created_contexts[context_id] = True
        return context_id
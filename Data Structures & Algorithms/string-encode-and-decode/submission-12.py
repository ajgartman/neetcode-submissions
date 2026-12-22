class Solution:

    def encode(self, strs: List[str]) -> str:
        string_length = len(strs)
        contents = ""
        for item in strs:
            contents += item + "BREAK"
		
        payload = f"{string_length}BREAK{contents}"
        return payload
    
    def decode(self, s: str) -> List[str]:
        
        decoded = s.split("BREAK")[:-1]
        length = decoded[0]
        contents = decoded[1:]
        
        return contents
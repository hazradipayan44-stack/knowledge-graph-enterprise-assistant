from pydantic import BaseModel, Field


class Entity(BaseModel):
    name: str = Field(description="Name of the entity")
    type: str = Field(
        description="Person, Company, Department, Project, Product or other"
    )


class Relationship(BaseModel):
    source: str = Field(description="Starting entity name")
    target: str = Field(description="Connected entity name")
    relation: str = Field(
        description="Relationship between the two entities"
    )


class KnowledgeExtraction(BaseModel):
    entities: list[Entity] = Field(default_factory=list)
    relationships: list[Relationship] = Field(default_factory=list)


class QuestionEntities(BaseModel):
    entities: list[str] = Field(default_factory=list)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, DateTime, Numeric, Table, Column, String, Integer
from datetime import datetime


class Base(DeclarativeBase):
    pass


vacancy_tag = Table(
    "vacancy_tag",
    Base.metadata,
    Column("vacancy_id", ForeignKey("vacancy.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id", ForeignKey("tag.id", ondelete="CASCADE"), primary_key=True)
)


class VacancyRow(Base):
    __tablename__ = "vacancy"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    salary: Mapped[int | None]
    status: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.now)

    applications: Mapped[list["ApplicationRow"]] = relationship(back_populates="vacancy")

    tags: Mapped[list["TagRow"]] = relationship(
        secondary=vacancy_tag,
        back_populates="vacancies"
    )


class ApplicationRow(Base):
    __tablename__ = "application"

    id: Mapped[int] = mapped_column(primary_key=True)
    vacancy_id: Mapped[int] = mapped_column(ForeignKey("vacancy.id", ondelete="CASCADE"))
    status: Mapped[str]

    vacancy: Mapped[VacancyRow] = relationship(back_populates="applications")


class TagRow(Base):
    __tablename__ = "tag"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

    # Обратная связь с вакансиями (понадобится на Шаге 3)
    vacancies: Mapped[list["VacancyRow"]] = relationship(
        secondary=vacancy_tag,
        back_populates="tags"
    )

